from detectron2.config import get_cfg
from detectron2 import model_zoo
from config_evaluation_training_label_error import cfg_eval
from my_config_custom_mapper import cfg_mapper

def set_cfg_eval():
    cfg = get_cfg()
    cfg.merge_from_file(model_zoo.get_config_file(cfg_eval.MODEL))
    
    cfg.DATASETS.TRAIN = cfg_eval.DATASET_TRAIN                                 
    cfg.DATASETS.VAL = cfg_eval.DATASET_VAL
    cfg.DATASETS.TEST = cfg_eval.DATASET_TEST
    cfg.MODEL.WEIGHTS = cfg_eval.MODEL_WEIGHTS     
    cfg.MODEL.DEVICE = cfg_eval.DEVICE
    cfg.DATALOADER.NUM_WORKERS = cfg_eval.DATALOADER_NUM_WORKERS
    cfg.MODEL.ROI_HEADS.NUM_CLASSES = len(cfg_eval.CLASS_LIST)
    cfg.OUTPUT_DIR = cfg_eval.OUTPUT_DIR
    cfg.INPUT.FORMAT = cfg_eval.INPUT_FORMAT
    cfg.MODEL.ROI_HEADS.SCORE_THRESH_TEST = cfg_eval.SCORE_THRESH_TEST
    
    cfg_mapper.DATASET = cfg_eval.DATASET
    cfg_mapper.DATA_AUGMENTATION = cfg_eval.DATA_AUGMENTATION
    cfg_mapper.INPUT_FORMAT = cfg_eval.INPUT_FORMAT
    cfg_mapper.INPUTS = cfg_eval.INPUTS
        
    cfg.MODEL.PIXEL_MEAN = cfg_eval.MEAN
    cfg.MODEL.PIXEL_STD = cfg_eval.STD
    
    return cfg