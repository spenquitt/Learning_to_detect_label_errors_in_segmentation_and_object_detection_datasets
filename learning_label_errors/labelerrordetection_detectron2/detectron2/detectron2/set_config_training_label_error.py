from detectron2.config import get_cfg as _get_cfg
from detectron2 import model_zoo
from config_training_label_error import cfg_err
from my_config_custom_mapper import cfg_mapper

def set_cfg():
    cfg_mapper.DATASET = cfg_err.DATASET
    cfg_mapper.INPUTS = cfg_err.INPUTS
    cfg_mapper.INPUT_FORMAT = cfg_err.INPUT_FORMAT
    cfg_mapper.TRANSFORM_LIST = cfg_err.TRANSFORM_LIST
    cfg_mapper.DATA_AUGMENTATION = cfg_err.DATA_AUGMENTATION
    
    cfg = _get_cfg()
    cfg.merge_from_file(model_zoo.get_config_file(cfg_err.MODEL))
    
    cfg.DATASETS.TRAIN = cfg_err.DATASET_TRAIN                                 
    cfg.DATASETS.VAL = cfg_err.DATASET_VAL
    cfg.DATASETS.TEST = cfg_err.DATASET_TEST
    
    cfg.MODEL.WEIGHTS = cfg_err.MODEL_WEIGHTS
    
    cfg.MODEL.ROI_HEADS.NUM_CLASSES = len(cfg_err.CLASS_LIST)     
    cfg.DATALOADER.NUM_WORKERS = cfg_err.DATALOADER_NUM_WORKERS
    cfg.SOLVER.CHECKPOINT_PERIOD = cfg_err.CHECKPOINT_PERIOD
    cfg.SOLVER.WARMUP_ITERS = cfg_err.SOLVER_WARMUP_ITERS
    cfg.SOLVER.GAMMA = cfg_err.SOLVER_GAMMA
    cfg.MODEL.ROI_HEADS.BATCH_SIZE_PER_IMAGE = cfg_err.ROI_HEADS_BATCH_SIZE_PER_IMAGE
    cfg.SOLVER.STEPS = cfg_err.SOLVER_STEPS
    cfg.SEED = cfg_err.SEED
    
    cfg.MODEL.DEVICE = cfg_err.DEVICE
    cfg.SOLVER.BASE_LR = cfg_err.LEARNING_RATE
    cfg.SOLVER.MAX_ITER = cfg_err.ITERATIONS
    cfg.SOLVER.IMS_PER_BATCH = cfg_err.BATCH_SIZE
    
    cfg.OUTPUT_DIR = cfg_err.OUT_PATH
    
    cfg.MODEL.PIXEL_MEAN = cfg_err.MEAN
    cfg.MODEL.PIXEL_STD = cfg_err.STD
    
    
    
    return cfg
    
