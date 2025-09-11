import os
import random
import numpy as np
import time
from tqdm import *
from glob import glob
from multiprocessing import Pool

from config_segm import cfg
from perturbation_algorithm_segm import perturbation

def init_worker():
    np.random.seed(os.getpid())
    
def prep_and_pert():
    random.seed(cfg.RANDOM_SEED)
    os.makedirs(cfg.PATH_PERT, exist_ok=True)

    try:
        os.remove(os.path.join(cfg.PATH_PERT, './labelErrorLog.txt'))
    except OSError:
        pass
    
    try:
        os.remove('./labelErrorLog.txt')
    except OSError:
        pass
    
    for mode in cfg.MODES:
        os.makedirs(os.path.join(cfg.PATH_PERT, mode), exist_ok=True)
            
        json_list = sorted(glob(os.path.join(cfg.PATH_ANNOTS, f'{mode}', '*.json')))
            
        with Pool(processes=cfg.NUM_WORKERS, initializer=init_worker) as p:
            with tqdm(total=len(json_list), desc='{}'.format(mode)) as pbar:
                for _ in p.imap_unordered(perturbation, json_list):
                    pbar.update()
            p.close()
            p.join()


if __name__ == '__main__':
    prep_and_pert()