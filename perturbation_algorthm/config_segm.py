from easydict import EasyDict as edict
import numpy as np
import os 


cfg = edict()

cfg.ERROR_RATE = 0.1
cfg.PERT_COPIES = 1
cfg.PERT_NAME = f'PerturbedDataset{cfg.ERROR_RATE}x{cfg.PERT_COPIES}'       # you can change the name

"""TODO: add paths to ground truth annotations and path to perturbed data"""
cfg.PATH_ANNOTS = '/path/to/ground truth/annotations'
cfg.PATH_PERT = f'/path/to/where/perturbed/data/is/saved'

cfg.MIN_SEG_SIZE = 200
cfg.MAX_SEG_SIZE = 10000
cfg.RANDOM_SEED = 17 
cfg.NUM_WORKERS = 80


cfg.MODES = ["train", "test"]
cfg.CLASSES = ["class1", "class2", "class3", ...]
cfg.PERTURBATION_TYPES = ['drop', 'flip', 'spawn'] 

"""FREELY SELECTABLE: uniform distribution over number of edges between 4 and 10 edges, polygon requires at least 4 coordinates"""
cfg.PROBS_SPAWN = [0, 0, 0, 1/7, 1/7, 1/7, 1/7, 1/7, 1/7, 1/7]    

cfg.LOG_FILE = []
cfg.LOG_FILE_PATH = os.path.join(cfg.PATH_PERT, "logLabelError.json")
cfg.IMG_ERRORS_DICT = {}