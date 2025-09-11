import numpy as np
import torch
import detectron2.data.transforms as T
from detectron2.data import detection_utils as utils

    
def perturbed_label_error_mapper(dataset_dict, cfg):
    images = []
    for input in cfg.INPUTS:
        img = utils.read_image(dataset_dict[f"{input}"], format=cfg.INPUT_FORMAT)
        images.append(img)
    
    image = np.concatenate(images, axis = 2)
    
    if cfg.DATA_AUGMENTATION == True:
        transform_list = cfg.TRANSFORM_LIST
        image, transforms = T.apply_transform_gens(transform_list, image.astype("float32"))
    
    image = np.ascontiguousarray(image)
    image = torch.as_tensor(image.transpose(2, 0, 1).astype("float32"))
    
    if cfg.DATA_AUGMENTATION == True:
        annos = [
            utils.transform_instance_annotations(annotation, transforms, image.shape[1:])
            for annotation in dataset_dict.pop("annotations")
        ]
        annos = utils.annotations_to_instances(annos, image.shape[1:])
    else:
        annos = utils.annotations_to_instances(dataset_dict["annotations"], image.shape[1:])
    
    annos = utils.filter_empty_instances(annos)

    return {
       "image": image,
       "image_id": dataset_dict["image_id"],
       "instances": annos, 
       "width": image.shape[2],       
       "height": image.shape[1]                      
    }


    
def custom_label_error_mapper(dataset_dict):
    from my_config_custom_mapper import cfg_mapper
    import copy
        
    # Implement a mapper, similar to the default DatasetMapper, but with your own customizations
    dataset_dict = copy.deepcopy(dataset_dict)  # it will be modified by code below
    annos_dict = perturbed_label_error_mapper(dataset_dict, cfg_mapper)
    
    return annos_dict