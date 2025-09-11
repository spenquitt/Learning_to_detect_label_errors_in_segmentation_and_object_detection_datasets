from PIL import Image, ImageDraw
import numpy as np
import json
import random
import os
import cv2

from config_objdet import cfg

"""TODO: CHOOSE THE RIGHT DATASET"""

"""PASCALVOC"""
from labels_voc import name2color

#"""COCO"""
#from labels_coco import name2color

def uniform_proba(class_count):
    flip_prob = 1 / (class_count - 1)       # uniform change
    matrix = np.full((class_count, class_count), flip_prob)
    np.fill_diagonal(matrix, 0)
    
    return matrix

def flip_label(obj_pert):
    classes = cfg.CLASSES
    class_count = len(classes)
    
    """choosing probability matrix"""
    matrix = uniform_proba(class_count)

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


def generate_rectangle(imgWidth, imgHeight):
    right_size = False 
    
    while right_size == False:
        width = random.uniform(1, imgWidth)
        height = random.uniform(1, imgHeight)
        
        area = height * width
        
        if area >= cfg.MIN_SEG_SIZE:
            right_size = True
    
    x = random.uniform(0, imgWidth - width)
    y = random.uniform(0, imgHeight - height)
    
    r_1 = [x, y]
    r_2 = [x + width, y]
    r_3 = [x + width, y + height]
    r_4 = [x, y + height]
    
    bbox_spawn = [x, y, x + width, y + height]
    new_spawn = [r_1, r_2, r_3, r_4]
    
    return bbox_spawn, new_spawn

def add_spawn(pert_json_path, legt_json_path, img_name):
    pert_annot = json.load(open(pert_json_path))  
    id_pert = len(pert_annot["objects"]) + 1
    
    imgWidth, imgHeight = pert_annot["imgWidth"], pert_annot["imgHeight"]
    bbox, vertices = generate_rectangle(imgWidth, imgHeight)
    
    legt_annot = json.load(open(legt_json_path))
    legt_id = len(legt_annot["objects"]) + 1
    
    new_class = np.random.choice(cfg.CLASSES, size=1)    
    verti_poly = []
    for vert in vertices:
        verti_poly.append([vert[0], vert[1]])

    new_obj = {'id': id_pert, 'label': new_class[0], 'bbox': bbox, 'polygon': verti_poly}
    pert_annot["objects"].append(new_obj)                                     # spawn is added as last object
            
    with open(pert_json_path, 'w') as pert_file:
        json.dump(pert_annot, pert_file, indent=4)
        
    new_obj_legt = {'id': legt_id, 'label': "spawn", 'bbox': bbox, 'polygon': verti_poly}
    legt_annot["objects"].append(new_obj_legt)
        
    with open(legt_json_path, 'w') as file:
        json.dump(legt_annot, file, indent=4)
        
    spawn_obj = {'type': 'spawn', 'label': new_class[0]}
    cfg.IMG_ERRORS_DICT["label_errors"].append(spawn_obj)
        
    cfg.LOG_FILE.append(f'Error in Image {img_name}: SPAWN {new_class[0]} \n') 
    
    pert_annot = json.load(open(pert_json_path)) 
    annotation_spawn_objects = [obj for obj in pert_annot["objects"]]
    
    return annotation_spawn_objects

def create_hsv_col_masks(annot_pert):
    height, width = annot_pert["imgHeight"], annot_pert["imgWidth"]
            
    objs = annot_pert["objects"]
            
    mask = np.zeros((height, width, 3))
    norm = np.zeros((height, width, 3))
    mask[:, :, :] = 255
    norm[:, :, :] = 255
            
    for obj in objs:    
        label = obj["label"]
        color = name2color[label] 
        box = obj["bbox"]
        r, g, b = color[0], color[1], color[2]
        x_min, y_min, x_max, y_max = int(box[0]), int(box[1]), int(box[2]), int(box[3])
                
        mask[y_min:y_max, x_min:x_max, 0] += r
        norm[y_min:y_max, x_min:x_max, 0] += 255
                
        mask[y_min:y_max, x_min:x_max, 1] += g
        norm[y_min:y_max, x_min:x_max, 1] += 255
                
        mask[y_min:y_max, x_min:x_max, 2] += b
        norm[y_min:y_max, x_min:x_max, 2] += 255
                
    image = mask / norm
            
    mask_img = Image.fromarray((image * 255).astype(np.uint8)).convert("RGB")
    
    return mask_img

def changing_legt_json_file(obj_err, legt_json_path, pert_type):
    legt_annot = json.load(open(legt_json_path))
    legt_objs = legt_annot["objects"]

    for obj_legt in legt_objs:
        if obj_legt["id"] == obj_err["id"]: 
            obj_legt["label"] = pert_type

    legt_annot["objects"] = legt_objs
    with open(legt_json_path, 'w') as file:
        json.dump(legt_annot, file, indent=4)

def perturbation(js_file):
    old_img_name = js_file.split('/')[-1].replace(".json", "")
    mode = js_file.split('/')[-2]
    
    """only training dataset is pertubed multiple times"""
    if mode == "test":
        pert_frequ = 1
    elif mode == "train":
        pert_frequ = cfg.PERT_COPIES
        
    for i in range(pert_frequ):
        if pert_frequ == 1:
            new_img_name = old_img_name
        else:
            if mode == "test":
                new_img_name = old_img_name
            elif mode == "train":
                """if an image is perturbed multiple times, it is denoted as 'imagename_1', 'imagename_2',..."""
                new_img_name = f"{old_img_name}_{i}"        

        """original annotation"""
        org_annot = json.load(open(js_file))

        """pert annotation"""
        pert_json_path = os.path.join(cfg.PATH_PERT, mode, f"{new_img_name}.json")
        pert_annot = org_annot
        pert_objs = pert_annot["objects"]
        
        pert_annot["objects"] = pert_objs
            
        with open(pert_json_path, 'w') as file:
            json.dump(pert_annot, file, indent=4)
        
        pert_annot = json.load(open(pert_json_path))
        pert_objs = pert_annot["objects"]
            
        """create label error ground truth json file"""
        legt_json_path = os.path.join(cfg.PATH_PERT, mode, f'{new_img_name}_legt_polys.json')

        """copy the original, set all labels to no error"""
        legt_annot = pert_annot                 
        legt_objs = legt_annot["objects"]
        
        for obj in legt_objs:
            obj["label"] = "no error"
            
        legt_annot["objects"] = legt_objs
        with open(legt_json_path, 'w') as file:
            json.dump(legt_annot, file, indent=4)
        
        pert_annot = json.load(open(pert_json_path))
        pert_objs = pert_annot["objects"]
        
        """all objects"""
        all_annotation_objects = [obj for obj in pert_objs]
                
        cfg.LOG_FILE = []           
                
        cfg.IMG_ERRORS_DICT = {"image": new_img_name, "label_errors": []}

        drop_objs = []
        for obj_pert in all_annotation_objects:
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
                                        
                pert_annot["objects"] = all_annotation_objects
                        
                with open(pert_json_path, 'w') as file:
                    json.dump(pert_annot, file, indent=4)
        
        all_annotation_objects = [obj for obj in all_annotation_objects if obj["id"] not in drop_objs]
        pert_annot["objects"] = all_annotation_objects
        with open(pert_json_path, 'w') as file:
            json.dump(pert_annot, file, indent=4)
                
        """logging"""
        with open(os.path.join(cfg.PATH_PERT, 'labelErrorLog.txt'), 'a', encoding='utf-8') as history_file:
            for log in cfg.LOG_FILE:
                history_file.write(log)
                    
        with open('./labelErrorLog.txt', 'a', encoding='utf-8') as history_file:
            for log in cfg.LOG_FILE:
                history_file.write(log)
            
        pert_annot["objects"] = all_annotation_objects
        with open(pert_json_path, 'w') as file:
            json.dump(pert_annot, file, indent=4)
                            
        log_labelerror_path = os.path.join(cfg.PATH_PERT, mode, f"{new_img_name}_logLabelErrors.json")
        perturbed_col_mask_path = os.path.join(cfg.PATH_PERT, mode, f"{new_img_name}_color.png")

        with open(log_labelerror_path, 'w') as file:
            json.dump(cfg.IMG_ERRORS_DICT, file)
                                
        col_pert_img = create_hsv_col_masks(pert_annot)
        col_pert_img.save(perturbed_col_mask_path)
            
        """for every label error save segmentation in LEGT"""
        legt_annot = json.load(open(legt_json_path))
        legt_objs = legt_annot["objects"]
            
        for obj in legt_objs:
            if obj["label"] != "no error":
                """save segmentation"""

                bbox = obj["bbox"]
                x0, y0, x1, y1 = bbox
                                
                obj["segmentation"] = [[x0, y0, x1, y0, x1, y1, x0, y1]]
                        
        legt_annot["objects"] = legt_objs
            
        with open(legt_json_path, 'w') as file:
            json.dump(legt_annot, file, indent=4)