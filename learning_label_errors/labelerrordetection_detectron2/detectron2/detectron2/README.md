# Learning to Detect Label Errors

Here you can find the code for training an instance segmentation model on simulated label errors. The trained instance segmenter serves as label error detector. The code for training and evaluation is based on Detectron2 library (https://github.com/facebookresearch/detectron2). If something is missing or you would like to use another network for training, you can find everything in Detectron2 repository.

## Installation

 First install the relevant packages

```pip install -r requirements_train.txt```

With the tutorial https://colab.research.google.com/github/mashyko/object_detection/blob/master/Detectron2_Tutorial.ipynb you can check that all important components of the Detectron2 library are installed.


In the config File 

```config_training_label error.py``` 

you set all training parameters and paths for the datasets. It is the only config file, you have to change. The script ```set_config_training_label_error.py``` passes the parameters to the model. The script ```my_config_custom_mapper.py``` contains the parameters that are needed by the custom dataset mapper. It also does not have to be changed, because it is already done by ```set_config_training_label_error.py```. The number of channels of the input image you determine with the length of the lists of ```cfg_err.MEAN``` and ```cfg_err.STD```.

In the framework Detectron2, you have to register the training and validation dataset and this is done in the script

```register_perturbed_label_error_data.py```

In this script in line 120 and 122 you determine the name of the dataset you want to register. It has to be the same name as the parameters ```cfg_err.DATASET_TRAIN``` and ```cfg_err.DATASET_VAL```. Otherwise the dataset is unknown. In the registration of the dataset, we distinguish two cases of perturbed datasets: multiple perturbations or only one time perturbation of the dataset. The only reason for it are the different names. If the training set of a perturbed dataset is perturbed multiple times, the perturbed images have the names ```imgname_0_color.png, imgname_1_color.png, imgname_2_color.png, ... ``` , but the RGB image and the prediction mask of the reference network have still the name ```imgname.png```. Before you start the training, please check whether your dataset can be registered correctly by the given script. If you want to train without a binary mask, you have to comment out the lines 26, 27, 79 and 80 in the script ```register_perturbed_label_error_data.py```. In the registration, we use the same record keys like the entries of the parameter ```cfg_err.INPUTS``` in the config file.

To concatenate the 9 or 12 channel input images, we wrote an own dataset mapper, you find in the script

```custom_label_error_mapper.py```

In line 9-11 the 9 or 12 channel input image is concatenated. Here we use the fact that the entries in ```cfg_err.INPUTS``` are the same as the keys in the registered dataset. 


If everything is set correctly, you can start the training with the script

```train_net_learning_label_errors.py```

The evaluation scripts are all based on COCOEvaluator and were only slightly adjusted. For evalution of the trained label error detector, important parameters you set in 

```config_evaluation_training_label_error.py```

To start the evaluation, you use the script

```evaluation_training_label_error.py```

With 

```python evaluation_training_label_error.py --eval```

you start the evaluation process for computing average precision. With

```python evaluation_training_label_error.py --eval_vals```

the metrics precision, recall, F1-score are computed as well as TPs, FPs, FNs numbers. For ```--eval_vals```, we have expanded the class ```COCOEval```  of Detectron2 in the script ```my_cocoeval.py```. If you want to compute other metrics, you can add it here. 

You always have to start first the evaluation with ```--eval```and only then ```--eval_vals```, because otherwise it does not work. In the script ```evaluation_training_label_error.py``` in lines 42, 43, 75 and 76 you have to set the right name of the registered dataset you want to evaluate. And in line 78, you have to set the right path to ```coco_instances_results.json```.