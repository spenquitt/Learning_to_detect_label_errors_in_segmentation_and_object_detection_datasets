from PIL import Image, ImageDraw
from random import randrange
from shapely.geometry import Polygon
from typing import List, Tuple
import numpy as np
import json
import random
import os
import cv2
import math

from config_segm import cfg

"""TODO: choose the right dataset"""

"""ADE20K"""
from labels_ade20k import name2color
#"""Cityscapes"""
#from labels_cityscapes import name2color


def sorting_json_file(perturbed_json_path):
    with open(perturbed_json_path,'r') as file:
        json_obj = json.load(file)

    objs = json_obj["objs"]
    
    for i,obj in enumerate(objs):
        obj["id"] = i
        
    json_obj["objs"] = objs
    
    with open(perturbed_json_path, 'w') as pert_file:
        json.dump(json_obj, pert_file, indent=4)

def flip_label(obj_pert):
    classes = cfg.CLASSES
    class_count = len(classes)
    
    """choosing probability matrix"""
    flip_prob = 1 / (class_count - 1)       # uniform change
    matrix = np.full((class_count, class_count), flip_prob)
    np.fill_diagonal(matrix, 0)

    lab = obj_pert["label"]
    
    # find initial state
    pos_state = classes.index(lab)
    state = np.full((class_count), 0)
    """current state as unit vector"""
    state[pos_state] = 1
    """getting transition probabilities of current label"""
    result = state.dot(matrix)
    new_label = np.random.choice(classes, size=1, p=result)[0]
    obj_pert["label"] = new_label
    
    return obj_pert
            

def check_error_size(legt_json_file):
    legt_js_file = json.load(open(legt_json_file))
    width, height = legt_js_file["width"], legt_js_file["height"]
    
    legt_objs = legt_js_file["objs"]
    
    all_err_ids = [obj["id"] for obj in legt_objs if obj["label"] != "no error"]

    right_size_ids = []
    for err_id in all_err_ids:
        size = (width, height)
        background = 0     
        
        binaryMaskImg = Image.new("L", size, background)
        
        # a drawer to draw into the image
        drawer = ImageDraw.Draw(binaryMaskImg)

        for obj in legt_objs:
            polygon = obj["polygon"]
            poly = tuple(tuple(pol) for pol in polygon)
            
            if obj["id"] == err_id:
                drawer.polygon((poly), fill=255)
            else:
                drawer.polygon((poly), fill=0)           
        
        errMask_arr = np.array(binaryMaskImg)

        coord = np.where(errMask_arr == 255)
        obj_size = len(coord[0])

        if obj_size >= cfg.MIN_SEG_SIZE and obj_size <= cfg.MAX_SEG_SIZE:
            right_size_ids.append(err_id)
    
    if len(all_err_ids) == len(right_size_ids):
        return True
    else:
        return False
    
"""
spawn generation: https://stackoverflow.com/questions/8997099/algorithm-to-generate-random-2d-polygon
"""

def random_angle_steps(steps: int, irregularity: float) -> List[float]:
    """Generates the division of a circumference in random angles.

    Args:
        steps (int):
            the number of angles to generate.
        irregularity (float):
            variance of the spacing of the angles between consecutive vertices.
    Returns:
        List[float]: the list of the random angles.
    """
    # generate n angle steps
    angles = []
    lower = (2 * math.pi / steps) - irregularity
    upper = (2 * math.pi / steps) + irregularity
    cumsum = 0
    for i in range(steps):
        angle = random.uniform(lower, upper)
        angles.append(angle)
        cumsum += angle

    # normalize the steps so that point 0 and point n+1 are the same
    cumsum /= (2 * math.pi)
    for i in range(steps):
        angles[i] /= cumsum
    return angles

def clip(value, lower, upper):
    """
    Given an interval, values outside the interval are clipped to the interval
    edges.
    """
    return min(upper, max(value, lower))

def generate_polygon(center: Tuple[float, float], avg_radius: float,
                     irregularity: float, spikiness: float,
                     num_vertices: int) -> List[Tuple[float, float]]:
    """
    Start with the center of the polygon at center, then creates the
    polygon by sampling points on a circle around the center.
    Random noise is added by varying the angular spacing between
    sequential points, and by varying the radial distance of each
    point from the centre.

    Args:
        center (Tuple[float, float]):
            a pair representing the center of the circumference used
            to generate the polygon.
        avg_radius (float):
            the average radius (distance of each generated vertex to
            the center of the circumference) used to generate points
            with a normal distribution.
        irregularity (float):
            variance of the spacing of the angles between consecutive
            vertices.
        spikiness (float):
            variance of the distance of each vertex to the center of
            the circumference.
        num_vertices (int):
            the number of vertices of the polygon.
    Returns:
        List[Tuple[float, float]]: list of vertices, in CCW order.
    """
    # Parameter check
    if irregularity < 0 or irregularity > 1:
        raise ValueError("Irregularity must be between 0 and 1.")
    if spikiness < 0 or spikiness > 1:
        raise ValueError("Spikiness must be between 0 and 1.")

    irregularity *= 2 * math.pi / num_vertices
    spikiness *= avg_radius
    angle_steps = random_angle_steps(num_vertices, irregularity)

    # now generate the points
    points = []
    angle = random.uniform(0, 2 * math.pi)
    for i in range(num_vertices):
        radius = clip(random.gauss(avg_radius, spikiness), 0, 2 * avg_radius)
        point = (int(center[0] + radius * math.cos(angle)),
                 int(center[1] + radius * math.sin(angle)))
        points.append(point)
        angle += angle_steps[i]
    return points

def generation_polygon(width, height):
    r = np.random.randint(10, 30)         
    x_center = random.randint(0+r,width-1-r)
    y_center = random.randint(0+r,height-1-r)
    numb_vert = np.random.choice(len(cfg.PROBS_SPAWN), 1, p=cfg.PROBS_SPAWN)[0]
    
    vertices = generate_polygon(center=(x_center, y_center),
                            avg_radius=r,
                            irregularity=0.35,
                            spikiness=0.05,
                            num_vertices=numb_vert)
    
    return vertices

def add_spawn(pert_json, labelerror_gt_json_path, new_img_name):  
    
    with open(pert_json,'r') as file:
        json_obj = json.load(file)
        
    id_pert = len(json_obj["objs"]) + 1
    
    width, height = json_obj["width"], json_obj["height"]
    
    vertices = generation_polygon(width, height)
    
    with open(labelerror_gt_json_path, 'r') as file:
        legt_json_obj = json.load(file)
        
    legt_id = len(legt_json_obj["objs"]) + 1
    
    new_class = np.random.choice(cfg.CLASSES, size=1)    
    
    verti_poly = []
    for vert in vertices:
        verti_poly.append([vert[0], vert[1]])
        
    new_obj = {'id': id_pert, 'label': new_class[0], 'polygon': verti_poly}
    json_obj["objs"].append(new_obj)                                     # spawn is added as last object
            
    with open(pert_json, 'w') as pert_file:
        json.dump(json_obj, pert_file, indent=4)
        
    new_obj_legt = {'id': legt_id, 'label': "spawn", 'polygon': verti_poly}
    legt_json_obj["objs"].append(new_obj_legt)
        
    with open(labelerror_gt_json_path, 'w') as file:
        json.dump(legt_json_obj, file, indent=4)
        
    spawn_obj = {'type': 'spawn', 'label': new_class[0]}
    cfg.IMG_ERRORS_DICT["label_errors"].append(spawn_obj)
        
    cfg.LOG_FILE.append(f'Error in Image {new_img_name}: SPAWN {new_class[0]} \n') 
         
    
    pert_annot = json.load(open(pert_json)) 
    annotation_spawn_objects = [obj for obj in pert_annot["objs"]]
    
    return annotation_spawn_objects

def changing_legt_json_file(obj_err, legt_json_path, pert_type):
    legt_annot = json.load(open(legt_json_path))
    legt_objs = legt_annot["objs"]

    for obj_legt in legt_objs:
        if obj_legt["id"] == obj_err["id"]: 
            obj_legt["label"] = pert_type

    legt_annot["objs"] = legt_objs
    with open(legt_json_path, 'w') as file:
        json.dump(legt_annot, file, indent=4)
        
        
def create_col_masks(pert_json_path):
    pert_annots = json.load(open(pert_json_path))
    width, height = pert_annots["width"], pert_annots["height"]
    
    objs = pert_annots["objs"]
            
    pert_mask = Image.new("RGB", (width, height), color="black")
    draw = ImageDraw.Draw(pert_mask)

    for obj in objs:
        label = obj["label"]
        polygon = obj["polygon"]
        poly = tuple(tuple(pol) for pol in polygon)

        color = name2color[label]

        draw.polygon((poly), fill=tuple(color))
            
    return pert_mask
    

def perturbation(js_file):
    old_img_name = js_file.split("/")[-1].replace(".json", "")
    mode = js_file.split('/')[-2]
    
    if mode == "validation":
        pert_frequ = 1
    elif mode == "training":
        pert_frequ = cfg.PERT_COPIES
        
    for i in range(pert_frequ):
        if pert_frequ == 1:
            new_img_name = old_img_name
        else:
            if mode == "training":
                new_img_name = f"{old_img_name}_{i}"
            elif mode == "validation":
                new_img_name = old_img_name
        
        result = False
        while result == False:
            """original annotation"""
            org_annot = json.load(open(js_file))

            """pert annotation"""
            pert_json_path = os.path.join(cfg.PATH_PERT, mode, f"{new_img_name}.json")
            pert_annot = org_annot
            pert_objs = pert_annot["objs"]
                
            pert_annot["objs"] = pert_objs
                    
            with open(pert_json_path, 'w') as file:
                json.dump(pert_annot, file, indent=4)
                
            pert_annot = json.load(open(pert_json_path))
            pert_objs = pert_annot["objs"]
                    
            """create label error ground truth json file"""
            legt_json_path = os.path.join(cfg.PATH_PERT, mode, f'{new_img_name}_legt_polys.json')

            """copy the original, set all labels to no error"""
            legt_annot = pert_annot                 
            legt_objs = legt_annot["objs"]
                
            for obj in legt_objs:
                obj["label"] = "no error"
                    
            legt_annot["objs"] = legt_objs
            with open(legt_json_path, 'w') as file:
                json.dump(legt_annot, file, indent=4)
                
            pert_annot = json.load(open(pert_json_path))
            pert_objs = pert_annot["objs"]
                
            """all objects"""
            all_annotation_objects = [obj for obj in pert_objs]
            
            """all visible, right sized and right labeled objects"""
            rel_ids = []
            for obj in pert_objs:
                if obj["area"] >= cfg.MIN_SEG_SIZE and obj["area"] <= cfg.MAX_SEG_SIZE:
                    rel_ids.append(obj["id"])

            possible_pert_objs = [obj for obj in all_annotation_objects if obj["id"] in rel_ids]
                        
            cfg.LOG_FILE = []           
                        
            cfg.IMG_ERRORS_DICT = {"image": new_img_name, "label_errors": []}

            drop_objs = []
            for obj_pert in possible_pert_objs:
                pert_bool = np.random.choice([True, False], size=1, p=[cfg.ERROR_RATE, 1 - cfg.ERROR_RATE])[0]
                        
                if pert_bool == True:
                    chosen_type = np.random.choice(['drop', 'flip', 'spawn'], size=1)[0]
                                            
                    if chosen_type == 'drop':
                        drop_objs.append(obj_pert["id"])
                        changing_legt_json_file(obj_pert, legt_json_path, "drop")
                        cfg.LOG_FILE.append(f'Error in Image {new_img_name}: DROP {obj_pert["label"]} \n')
                        drop_obj = {'type': 'drop', 'label': obj_pert["label"]}
                        cfg.IMG_ERRORS_DICT["label_errors"].append(drop_obj)
                        
                    elif chosen_type == 'flip':
                        old_label = obj_pert["label"]
                        obj_pert = flip_label(obj_pert)
                        pos_obj = [i for i, obj in enumerate(all_annotation_objects) if obj["id"] == obj_pert["id"]][0]
                        all_annotation_objects[pos_obj] = obj_pert
                        changing_legt_json_file(obj_pert, legt_json_path, "flip")
                        cfg.LOG_FILE.append(f'Error in Image {new_img_name}: FLIP {old_label} in {obj_pert["label"]} \n')
                        flip_obj = {'type': 'flip', 'label_before': old_label, 'label_after': obj_pert["label"]}
                        cfg.IMG_ERRORS_DICT["label_errors"].append(flip_obj)
                                    
                    elif chosen_type == 'spawn':
                        """spawn polygon is already added in labelerror gt polygon json file in function adding_spawn"""
                        all_annotation_objects = add_spawn(pert_json_path, legt_json_path, new_img_name)
                                                
                    pert_annot["objs"] = all_annotation_objects
                                
                    with open(pert_json_path, 'w') as file:
                        json.dump(pert_annot, file, indent=4)
            
            all_annotation_objects = [obj for obj in all_annotation_objects if obj["id"] not in drop_objs]
            pert_annot["objs"] = all_annotation_objects
            with open(pert_json_path, 'w') as file:
                json.dump(pert_annot, file, indent=4)
                
            result = check_error_size(legt_json_path)
                    
        """logging"""
        with open(os.path.join(cfg.PATH_PERT, 'labelErrorLog.txt'), 'a', encoding='utf-8') as history_file:
            for log in cfg.LOG_FILE:
                history_file.write(log)
                        
        with open('./labelErrorLog.txt', 'a', encoding='utf-8') as history_file:
            for log in cfg.LOG_FILE:
                history_file.write(log)
                
        pert_annot["objs"] = all_annotation_objects
        with open(pert_json_path, 'w') as file:
            json.dump(pert_annot, file, indent=4)
        
        sorting_json_file(pert_json_path)
                                
        log_labelerror_path = os.path.join(cfg.PATH_PERT, mode, f"{new_img_name}_logLabelErrors.json")
        perturbed_col_mask_path = os.path.join(cfg.PATH_PERT, mode, f"{new_img_name}_color.png")

        with open(log_labelerror_path, 'w') as file:
            json.dump(cfg.IMG_ERRORS_DICT, file)
        
        col_pert_img = create_col_masks(pert_json_path)
        col_pert_img.save(perturbed_col_mask_path)
                
        """for every label error save segmentation in LEGT"""
        """it needs to be done at the end, when all errors are added/dropped/changed"""
                
        legt_annot = json.load(open(legt_json_path))
        legt_objs = legt_annot["objs"]
        
        width, height = legt_annot["width"], legt_annot["height"]
                
        for obj in legt_objs:
            if obj["label"] != "no error":
                size = (width, height)
                background = 0     
                
                binaryMaskImg = Image.new("L", size, background)
                
                # a drawer to draw into the image
                drawer = ImageDraw.Draw(binaryMaskImg)

                for obj_legt in legt_objs:
                    polygon = obj_legt["polygon"]
                    poly = tuple(tuple(pol) for pol in polygon)
                    
                    if obj_legt["id"] == obj["id"]:
                        drawer.polygon((poly), fill=255)
                    else:
                        drawer.polygon((poly), fill=0)  
                        
                idMask_arr = np.array(binaryMaskImg)
                coord = np.where(idMask_arr == 255)
                    
                """save object size"""
                obj_size = len(coord[0])
                obj["obj_size"] = obj_size
                    
                """save bounding box on pixel level"""
                x_points = [int(x_coord) for x_coord in coord[1]]
                y_points = [int(y_coord) for y_coord in coord[0]]
                
                bot_left_x = min(x_points)
                bot_left_y = min(y_points)
                top_right_x = max(x_points)
                top_right_y = max(y_points)
                
                bbox = [bot_left_x, bot_left_y, top_right_x, top_right_y]
                obj["bbox"] = bbox
                    
                """save segmentation"""
                contours, _ = cv2.findContours(idMask_arr, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
                    
                segmentation = []
                for contour in contours:
                    contour = contour.flatten().tolist()        # [x1, y1, x2, y2, ... , xn, yn]
                    
                    """each polygon needs to have at least 6 coordinates and to each x value needs to be a y value"""
                    if len(contour) > 5 and len(contour) % 2 == 0:
                            segmentation.append(contour)
                        
                obj["segmentation"] = segmentation
                            
        legt_annot["objs"] = legt_objs
                
        with open(legt_json_path, 'w') as file:
            json.dump(legt_annot, file, indent=4)

        