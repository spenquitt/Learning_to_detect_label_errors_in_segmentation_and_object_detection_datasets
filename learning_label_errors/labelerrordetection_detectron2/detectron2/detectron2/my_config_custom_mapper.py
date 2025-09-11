from easydict import EasyDict as edict
import detectron2.data.transforms as T


"""config file for custom label error mapper"""

cfg_mapper = edict()

cfg_mapper.DATASET = "Cityscapes"
cfg_mapper.DATA_AUGMENTATION = False
cfg_mapper.INPUT_FORMAT = "BGR"
cfg_mapper.INPUTS = ['rgb', 'pert_gt', 'segm']
cfg_mapper.TRANSFORM_LIST = [T.RandomFlip(horizontal=True)]