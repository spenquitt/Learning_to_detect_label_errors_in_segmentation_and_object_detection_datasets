# Learning to Detect Label Errors by Making Them: A Method for Segmentation and Object Detection Datasets

GitHub Repository of the paper https://arxiv.org/abs/2508.17930.

In the folder ```learning_label_errors```, you find the code to train an instance segmentation model on simulated label errors. The trained instance segmentation model is the label error detector that is able to detect simulated and real label errors.

In the folder ```perturbation_algorithm```, you find the code to simulate label errors in object detection, semantic segmentation and instance segmentation datasets.

In both folders, there is an own README for more instructions. To run the code, you can create a new venv with Python 3.9 or higher. This venv can be used for the algorithm and for training.

If you have any questions or comments about the code, please open an issue.

The real label errors found in the Cityscapes dataset will also be published here soon.