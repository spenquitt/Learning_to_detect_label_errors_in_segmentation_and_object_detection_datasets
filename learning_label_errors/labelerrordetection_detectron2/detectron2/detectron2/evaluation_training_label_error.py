import os
import numpy as np
import argparse
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval
from custom_label_error_mapper import custom_label_error_mapper
from detectron2.evaluation import COCOEvaluator, inference_on_dataset
from detectron2.data import build_detection_test_loader
from detectron2.engine import DefaultPredictor
from detectron2.utils.logger import setup_logger
from detectron2.data import MetadataCatalog

from register_perturbed_label_error_data import register_datasets
from set_config_evaluation_training_label_error import set_cfg_eval
from config_evaluation_training_label_error import cfg_eval



def evaluate_preds():   
    setup_logger()
    register_datasets(cfg_eval)
    cfg = set_cfg_eval()
    
    eval_log = cfg_eval.LOG_EVALUATION
    
    if cfg_eval.NEW_LOG_FILE == True:
        try:
            os.remove(eval_log)
        except OSError:
            pass
    else:
        with open(eval_log, 'a', encoding='utf-8') as log_file:
            log_file.write(f'\n\n\n') 

    with open(eval_log, 'a', encoding='utf-8') as log_file:
        log_file.write(f'Evaluation type: {cfg_eval.EVALUATION_TASK}, Model checkpoint: {cfg_eval.CHECKPOINT}, score threshold: {cfg_eval.SCORE_THRESH_TEST}, pert data: {cfg_eval.PERT_DATA}\n\n')
        
    # Create predictor instance
    predictor = DefaultPredictor(cfg)
    
    """TODO: set the right name of registered dataset"""
    evaluator = COCOEvaluator(f"PerturbedDataset_{cfg_eval.EVAL_MODE}", (cfg_eval.EVALUATION_TASK,), False, output_dir=cfg_eval.OUTPUT_DIR)
    val_loader = build_detection_test_loader(cfg, f"PerturbedDataset_{cfg_eval.EVAL_MODE}", mapper=custom_label_error_mapper)
    results = inference_on_dataset(predictor.model, val_loader, evaluator)
    
    with open(eval_log, 'a', encoding='utf-8') as log_file:
        log_file.write(f'AP: {results[cfg_eval.EVALUATION_TASK]["AP"]}\n')
        log_file.write(f'AP50: {results[cfg_eval.EVALUATION_TASK]["AP50"]}\n')
        log_file.write(f'AP75: {results[cfg_eval.EVALUATION_TASK]["AP75"]}\n')
        log_file.write(f'APs: {results[cfg_eval.EVALUATION_TASK]["APs"]}\n')
        log_file.write(f'APm: {results[cfg_eval.EVALUATION_TASK]["APm"]}\n')
        log_file.write(f'APl: {results[cfg_eval.EVALUATION_TASK]["APl"]}\n')
        log_file.write(f'{results}')        
  

def get_tp_fp_fn_val():
    from my_cocoeval import COCOeval
    
    setup_logger()
    register_datasets(cfg_eval)
    cfg = set_cfg_eval()
    
    eval_log = cfg_eval.LOG_TP_FP_FN

    if cfg_eval.NEW_LOG_FILE == True:
        try:
            os.remove(eval_log)
        except OSError:
            pass
    else:
        with open(eval_log, 'a', encoding='utf-8') as log_file:
            log_file.write(f'\n\n\n')   
    
    """TODO: set the right name of registered dataset"""
    evaluator = COCOEvaluator(f"PerturbedDataset_{cfg_eval.EVAL_MODE}", (cfg_eval.EVALUATION_TASK,), False, output_dir=cfg_eval.OUTPUT_DIR)
    cocoGt = COCO(MetadataCatalog.get(f"PerturbedDataset_{cfg_eval.EVAL_MODE}").json_file)
    """TODO: set the path to coco_instances_results.json"""
    cocoDt = cocoGt.loadRes(f"./PATH/TO/coco_instances_results.json") 
    cocoEval = COCOeval(cocoGt,cocoDt,cfg_eval.EVALUATION_TASK)
    
    cocoEval.params.iouThrs = np.linspace(cfg_eval.IOU_THRESH, cfg_eval.IOU_THRESH, int(np.round((cfg_eval.IOU_THRESH - cfg_eval.IOU_THRESH) / .05)) + 1, endpoint=True)
    cocoEval.params.areaRng = cfg_eval.AREA_RANGE
    cocoEval.params.maxDets = cfg_eval.MAX_DETS
    cocoEval.params.areaRngLbl = cfg_eval.AREA_RANGE_LABEL
    
    with open(eval_log, 'a', encoding='utf-8') as log_file:
        log_file.write(f'All images, IOU thresholds: {cfg_eval.IOU_THRESH}:{cfg_eval.IOU_THRESH}, area range: {cfg_eval.AREA_RANGE}, max dets: {cfg_eval.MAX_DETS}, Model checkpoint: {cfg_eval.CHECKPOINT}, score thresh: {cfg_eval.SCORE_THRESH_TEST}, pert data: {cfg_eval.PERT_DATA}\n\n')
    
    cocoEval.evaluate()
    cocoEval.accumulate_tp_fp_fn(log_file=eval_log)
  
    

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--eval", help="Evaluation of predictions", action="store_true")
    parser.add_argument("--eval_vals", help="Calculate TPs, FPs and FNs", action="store_true")
    
    args = parser.parse_args()
    
    if args.eval:
        evaluate_preds()
    elif args.eval_vals:
        get_tp_fp_fn_val()
        

if __name__ == '__main__':
    main()
    