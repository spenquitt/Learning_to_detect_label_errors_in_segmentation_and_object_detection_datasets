from easydict import EasyDict as edict
import detectron2.data.transforms as T
import numpy as np


cfg_err = edict()

cfg_err.NUM_TRAINING = 1
cfg_err.DATASET = "DATASET NAME"                # Cityscapes, PascalVOC, COCO, ADE20K
cfg_err.PERT_DATA = "Perturbed Data Set"        # name of the perturbed dataset from perturbation algorithm
cfg_err.PRED_NET = "Name Of Reference Network"  # if you would like to use it in cfg_err.PRED_PATH

cfg_err.PERT_COPIES = 1         # number of copies of perturbed training set

cfg_err.RGB_PATH = "/path/to/rgb/images"        # path to rgb input images
cfg_err.GT_PATH = "/path/to/gt/masks"   # for predictions on real label errors
cfg_err.PERT_PATH = "/path/to/perturbed/dataset"    # path to perturbed gt masks
cfg_err.PRED_PATH = "/path/to/prediction/masks"     # path to reference network's prediction masks
cfg_err.PERT_BINARY_PATH = "/path/to/binary/masks/pert/vs/pred"     # path to binary masks between perturbed and prediction masks
cfg_err.GT_BINARY_PATH = "/path/to/binary/masks/gt/vs/pred"         # path to binary masks between gt and prediction masks
cfg_err.OUT_PATH = "/path/where/training/results/are/saved"         # path to training results

cfg_err.LOG_TRAIN = "/path/to/log/file"             # path to training log file with training parameters
cfg_err.LOG_EVALUATION = "/path/to/log/evaluation"  # path to evaluation log file with evaluation results

cfg_err.DATASET_TRAIN = ("RegisteredTrainingDataset",)      # same dataset name as in registered datasets
cfg_err.DATASET_VAL = ("RegisteredValidationData",)         # same dataset name as in registered datasets
cfg_err.DATASET_TEST = ()                                   # we only use a train and validation dataset

cfg_err.MODEL = 'Misc/cascade_mask_rcnn_R_50_FPN_3x.yaml'   # cascade mask-rcnn, another instance segmetnation mdoel can be used as well
cfg_err.MODEL_WEIGHTS = ""                                  # we train from scratch

cfg_err.CLASS_LIST = ["error"]      # or ["drop","flip","spawn"] 
cfg_err.DATALOADER_NUM_WORKERS = 5
cfg_err.INPUT_FORMAT = "RGB"
cfg_err.CHECKPOINT_PERIOD = 25000
cfg_err.SOLVER_WARMUP_ITERS = 1000
cfg_err.SOLVER_GAMMA = 0.1
cfg_err.ROI_HEADS_BATCH_SIZE_PER_IMAGE = 128
cfg_err.SOLVER_STEPS = (80000, 120000) 

cfg_err.DATA_AUGMENTATION = True 
cfg_err.TRANSFORM_LIST = [                                              # data augmentations are set here for custom dataset mapper
            T.RandomFlip(horizontal=True),
            T.RandomRotation(angle=[-10,10]),
            T.RandomCrop(crop_type='relative', crop_size=(0.8, 0.8)),
            T.ResizeShortestEdge(short_edge_length=800, max_size=1333)          # values for PascalVOC, change if it is another dataset
        ]

cfg_err.SEED = 10
cfg_err.DEVICE = "cuda"
cfg_err.LEARNING_RATE = 0.01
cfg_err.ITERATIONS = 150000
cfg_err.BATCH_SIZE = 10

"""values in inputs list has to be the same like the keys in the registered dataset script"""
cfg_err.INPUTS = ["rgb", "pert", "pred", "pert_binary"]     # rgb, gt, pred, pert, pert_binary, gt_binary

"""
    Compute mean and std of RGB image and perturbed mask. Set the same values for perturbed, predicted and binary mask.
    For 9-channel input, mean and std have length 9. For 12-channel input, mean and std have length 12.
    With the length of mean and std you set the number of channels of input image.
"""

cfg_err.MEAN = []
cfg_err.STD = []