import numpy as np
import os
import json
import cv2
from glob import glob
from detectron2.structures import BoxMode
from detectron2.data import MetadataCatalog, DatasetCatalog


def no_pert_copies(cfg, mode):
    dataset_dicts = []

    """set image names, so that all information of the image can be collected"""
    img_names = sorted(glob(os.path.join(cfg.PERT_PATH, mode, "*_color.png")))
            
    for img_name in img_names:
        record = {}
        rgb_path = os.path.join(cfg.RGB_PATH, mode, f"{img_name}.jpg")
        height, width = cv2.imread(rgb_path).shape[:2]
            
        record["file_name"] = rgb_path
        record["rgb"] = rgb_path
        record["gt"] = os.path.join(cfg.GT_PATH, mode, f"{img_name}.png")
        record["pert"] = os.path.join(cfg.PERT_PATH, mode, f"{img_name}_color.png")
        record["pred"] = os.path.join(cfg.PRED_PATH, mode, f"{img_name}.png")
        record["pert_binary"] = os.path.join(cfg.PERT_BINARY_PATH, mode, f"{img_name}.png")
        record["gt_binary"] = os.path.join(cfg.GT_BINARY_PATH, mode, f"{img_name}.png")
        record["image_id"] = img_name   # name as ID
        record["height"] = height
        record["width"] = width
        
        """legt polygons with simulated label errors of perturbation algorithm"""
        legt_json = os.path.join(cfg.PERT_PATH, mode, f'{img_name}_legt_polys.json')
        legt_annot = json.load(open(legt_json))
        objects = legt_annot["objects"]
                
        annot_objs = []
        for obj in objects:
            if obj["label"] != "no error":                            
                annot = {
                    "bbox": obj["bbox"],
                    "bbox_mode": BoxMode.XYXY_ABS,
                    "category_id": 0,                                   # only class error
                    "segmentation": obj["segmentation"]
                } 
                        
                annot_objs.append(annot)
                        
        record["annotations"] = annot_objs
        dataset_dicts.append(record)
        
    return dataset_dicts

def pert_copies(cfg, mode):
    dataset_dicts = []

    """set original image names, so that all information of the image can be collected"""
    img_names = sorted(glob(os.path.join(cfg.PERT_PATH, mode, "*_color.png")))

    for img_name in img_names:
        rgb_path = os.path.join(cfg.RGB_PATH, mode, f"{img_name}.jpg")
        height, width = cv2.imread(rgb_path).shape[:2]
        
        """with multiple pert copies, the perturbed names differ from original name"""
        name_arr = []
        names = sorted(glob(os.path.join(cfg.PERT_PATH, mode, f"{img_name}*color.png")))

        for name in names:
            nam = name.split("/")[-1].replace("_color.png", "")
            name_arr.append(nam)
        
        for new_name in name_arr:
            record = {}
            record["file_name"] = rgb_path
            record["rgb"] = rgb_path
            record["gt"] = os.path.join(cfg.GT_PATH, mode, f"{img_name}.png")
            record["pert"] = os.path.join(cfg.PERT_PATH, mode, f"{new_name}_color.png")
            record["pred"] = os.path.join(cfg.PRED_PATH, mode, f"{img_name}.png")
            record["pert_binary"] = os.path.join(cfg.PERT_BINARY_PATH, mode, f"{new_name}.png")
            record["gt_binary"] = os.path.join(cfg.GT_BINARY_PATH, mode, f"{img_name}.png")
            record["image_id"] = new_name   # name as ID
            record["height"] = height
            record["width"] = width
                    
            legt_json = os.path.join(cfg.PERT_PATH, mode, f'{new_name}_legt_polys.json')
            legt_annot = json.load(open(legt_json))
            objects = legt_annot["objects"]
                    
            annot_objs = []
            for obj in objects:
                if obj["label"] != "no error":                            
                    annot = {
                        "bbox": obj["bbox"],
                        "bbox_mode": BoxMode.XYXY_ABS,
                        "category_id": 0,
                        "segmentation": obj["segmentation"]
                    } 
                            
                    annot_objs.append(annot)
                            
            record["annotations"] = annot_objs
                
            dataset_dicts.append(record)
        
    return dataset_dicts

def get_labelerror_dicts(cfg, mode):
    """for pert copies > 1, the image names are different from original"""

    if cfg.PERT_COPIES == 1:
        dataset_dicts = no_pert_copies(cfg, mode)
    elif cfg.PERT_COPIES > 1:
        dataset_dicts = pert_copies(cfg, mode)
        
    return dataset_dicts

def register_datasets(cfg):
    
    for mode in ['train', 'test']:
        DatasetCatalog.register("PerturbedDataset_" + mode, lambda mode=mode: get_labelerror_dicts(cfg, mode))      
                                                                                                                                                                       
        MetadataCatalog.get("PerturbedDataset_" + mode).set(thing_classes=cfg.CLASS_LIST)      