import os
from detectron2.engine import DefaultTrainer
from register_perturbed_label_error_data import register_datasets

from loss_training_label_error import ValidationLoss
from set_config_training_label_error import set_cfg
from config_training_label_error import cfg_err

    
                                        

if __name__ == '__main__':
    register_datasets(cfg_err)

    os.makedirs(cfg_err.OUT_PATH, exist_ok=True)

    cfg = set_cfg()
    
    trainer = DefaultTrainer(cfg)
    val_loss = ValidationLoss(cfg)

    trainer.register_hooks([val_loss])
    trainer._hooks = trainer._hooks[:-2] + trainer._hooks[-2:][::-1]
    trainer.resume_or_load(resume=False)
    trainer.train()
