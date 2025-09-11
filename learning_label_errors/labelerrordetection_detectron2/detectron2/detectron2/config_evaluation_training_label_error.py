from easydict import EasyDict as edict
import os
import json
import numpy as np

cfg_eval = edict()

cfg_eval.NUM_TRAINING = 1
cfg_eval.DATASET = "DATASET NAME"
cfg_eval.PERT_DATA = "Perturbed Data Set"
cfg_eval.PRED_NET = "Name Of Reference Network"

cfg_eval.PERT_COPIES = 1         # how often was the perturbed dataset perturbed

cfg_eval.RGB_PATH = "/path/to/rgb/images"
cfg_eval.GT_PATH = "/path/to/gt/masks"   # for predictions on real label errors
cfg_eval.PERT_PATH = "/path/to/perturbed/dataset"
cfg_eval.PRED_PATH = "/path/to/prediction/masks"
cfg_eval.PERT_BINARY_PATH = "/path/to/binary/masks/pert/vs/pred"
cfg_eval.GT_BINARY_PATH = "/path/to/binary/masks/gt/vs/pred"

cfg_eval.DATASET_TRAIN = ("RegisteredTrainingDataset",)  
cfg_eval.DATASET_VAL = ("RegisteredValidationData",)
cfg_eval.DATASET_TEST = ()

cfg_eval.MODEL = 'Misc/cascade_mask_rcnn_R_50_FPN_3x.yaml' 
cfg_eval.CHECKPOINT = "model_final.pth"

cfg_eval.WEIGHTS_PATH = "/path/to/weights"
cfg_eval.MODEL_WEIGHTS = os.path.join(cfg_eval.WEIGHTS_PATH, cfg_eval.DATASET, f'training_{cfg_eval.NUM_TRAINING}', cfg_eval.CHECKPOINT)

cfg_eval.CLASS_LIST = ["error"]             # or ["drop","flip","spawn"]
cfg_eval.DATALOADER_NUM_WORKERS = 5
cfg_eval.DATA_AUGMENTATION = False 

cfg_eval.EVAL_MODE = "val"              # or train     
cfg_eval.EVALUATION_TASK = "segm"       # or bbox

cfg_eval.OUTPUT_DIR = os.path.join(cfg_eval.WEIGHTS_PATH, "{}/training_{}".format(cfg_eval.DATASET, cfg_eval.NUM_TRAINING))
cfg_eval.LOG_EVALUATION = os.path.join(cfg_eval.OUTPUT_DIR, "eval_{}_training_{}_{}.txt".format(cfg_eval.EVAL_MODE, cfg_eval.NUM_TRAINING, cfg_eval.EVALUATION_TASK))
cfg_eval.LOG_TP_FP_FN = os.path.join(cfg_eval.OUTPUT_DIR, "eval_{}_tp_fp_fn_training_{}_{}.txt".format(cfg_eval.EVAL_MODE, cfg_eval.NUM_TRAINING, cfg_eval.EVALUATION_TASK))
cfg_eval.NEW_LOG_FILE = False 
cfg_eval.AREA_RANGE = [[0 ** 2, 1e5 ** 2]]
cfg_eval.MAX_DETS = [100]
cfg_eval.AREA_RANGE_LABEL = ['all']
                  

cfg_eval.DEVICE = "cuda"
cfg_eval.INPUTS = ['rgb', 'pert', 'pred', 'pert_binary']     # rgb, gt, pred, score_avg, score_max, pert, pert_binary, gt_binary
cfg_eval.INPUT_FORMAT = "RGB"
cfg_eval.SCORE_THRESH_TEST = 0.1
cfg_eval.IOU_THRESH = 0.1

"""set the same values like in training"""
cfg_eval.MEAN = []
cfg_eval.STD = []
