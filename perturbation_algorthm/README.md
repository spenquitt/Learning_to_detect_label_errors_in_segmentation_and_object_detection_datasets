# Perturbation Algorithm

This is the code for the perturbation algorithm to simulate label errors in object detection, semantic segmentation and instance segmentation datasets.

## Installation

First install the relevant packages:

```pip install -r requirements_pertalg.txt```

## Dataset Preparations

The perturbation algorithm simulates three different types of label errors: *drops* (delete label), *flips* (change class of label), *spawns* (invent labels). 
For perturbation of an arbitrary dataset, you need to have the ground truth annotation files in following structure:

```
gt_annots/
|   ├── train
|   |   ├── gt_annots_train_img1.json
|   |   ├── gt_annots_train_img2.json
|   |   ├── gt_annots_train_img3.json
|   |   ...
|   ├── test
|   |   ├── gt_annots_test_img1.json
|   |   ├── gt_annots_test_img2.json
|   |   ├── gt_annots_test_img3.json
|   |   ...
```

## Dataset Preparations - Object Detection

For object detection, there already exists two label files for COCO (```labels_coco.py```) and PascalVOC (```labels_voc.py```). These files establish an assignment between class and color for the respective dataset. If you would like to use another dataset, you have to create another label file. In the label files, you have to add a ```name2color```dictionary to get for each class name the corresponding color. The colors are used for the perturbed ground truth masks.

The scripts ```config_objdet.py```, ```prep_and_perturbation_objdet.py``` and ```perturbation_algorithm_objdet.py``` belong to the perturbation of object detection datasets. To generate a perturbed dataset, set all the relevant parameters in the config file ```config_objdet.py```. The ```ERROR_RATE``` describes the probability that a ground truth annotation is perturbed. The parameter ```PERT_COPIES```determine how often the training set is perturbed as type of a data augmentation. The test set is always perturbed only one time. Then set the ```PATH_ANNOTS``` variable to the path of the ground truth annotations. ```PATH_PERT``` is the path, where the perturbed data is saved. You can also determine with ```MIN_SEG_SIZE``` that only objects with a certain size are perturbed. For the respective dataset you have to add the class names as well.

For object detection, each image in the training and test set must have a corresponding JSON file that saves the ground truth annotations. The ground truth annotations for an arbitrary image of an object detection dataset can be saved as follows in a json file:

```
{
    "imgWidth": X,
    "imgHeight": Y,
    "objects": [
        {
            "id": 0,
            "label": class_X,
            "bbox": [x,y,w,h],
            "polygon": [
                [x,y],
                [x+w,y],
                [x+w,y+h],
                [x,y+h]
            ]
        },
        {
            "id": 1,
            "label": ....
        }
        ....
    ]
}
```

The image width and height are important for spawn generation. We also need the object IDs so that the objects can be distinguished. The labels are the class names. Bounding boxes can be in XYXY or XYWH format. If the bounding boxes are in XYWH format, it is easier to generate a polygon from the bounding box. For object detection, the polygon of a bounding box consists of the four edge points of each bounding box. In line 10 in script ```perturbation_algorithm_objdet.py```, you have to comment out the datasets, which you do not use.

For object detection datasets, you start the perturbation algorithm with

```python prep_and_perturbation_objdet.py```


## Dataset Preparations - Semantic Segmentation 

For semantic segmentation, we already implemented the datasets Cityscapes (```labels_cityscapes.py```) and ADE20K (```labels_ade20k.py```). Here as well, if you would like use another semantic segmentation dataset, you have to create a label file with a ```name2color``` dictionary. 

For the perturbation of semantic segmentation datasets, you use the scripts ```config_segm.py```, ```prep_and_perturbation_segm.py``` and ```perturbation_algorithm_segm.py```. To generate a perturbed dataset, set all the relevant parameters in the config file ```config_segm.py```. It is the same as for object detection. The parameter ```PROBS_SPAWN``` describes the probability distribution for the number of edges for generated spawns, which can be changed as desired.

**Note:** From line 184 in script ```perturbation_algorithm_segm.py```, parameters for the spawn generation are already determined as averaged radius ```r```, ```irregularity``` and ```spikiness```. These parameters can be changed as desired as well.

For semantic segmentation, the ground truth annotations for an arbitrary image can be saved as follows:

```
{
    "imgWidth": X,
    "imgHeight": Y,
    "objects": [
        {
            "id": 0,
            "label": class_X,
            "polygon": [
                [a,b],
                [c,d],
                [e,f],
                [g,h],
                ....
            ]
        },
        {
            "id": 1,
            "label": ....
        }
        ....
    ]
}
```

Here the polygon describes the edge points of the ground truth segmentation of each object. In line 14 in script ```perturbation_algorithm_segm.py```, you have to comment out the datasets, which you do not use.

**Important:** If you would like to perturb the Cityscapes dataset, be aware that you may need to edit the paths in the algorithm, as the Cityscapes ground truth data is separated into folders for each city.

For semantic segmentation datasets, you start the perturbation algorithm with

```python prep_and_perturbation_segm.py```


## Perturbation Results

Each image that is perturbed gets four different outputs. The file ```img1.json``` consists all perturbed GT annotations. It is analogously to the ground truth annotation file besides the simulated label errors. The image ```img1_color.png``` is the perturbed ground truth mask consisting of label errors. Here the colors of the labels scripts are used. In the file ```img1_legt_polys.json``` all the simulated label errors (drops, flips, spawns) are collected and it serves as training data of the label error detector. The file ```img1_logLabelErrors.json``` is only a logging file.