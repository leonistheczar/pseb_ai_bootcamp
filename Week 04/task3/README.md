# Smart Scene Recognition

## Dataset
Intel Image Classification: https://www.kaggle.com/datasets/puneet6060/intel-image-classification

## Setup and execution
Use Google Colab CPU runtime with PyTorch, Torchvision, KaggleHub, NumPy, Pandas, Pillow, Matplotlib and Scikit-learn. Run project.ipynb from top to bottom. Review duplicate candidates before training. Dataset and pretrained weights are downloaded automatically. The held-out prediction demo needs no external upload.

## Architecture
Two-block CNN (16 and 32 channels), adaptive pooling and six logits; compare baseline, regularized CNN and frozen ImageNet ResNet-18 with a six-class head.

## Hardware
Device: cpu; architecture: x86_64; logical CPUs: 2; PyTorch: 2.14.1+cpu.

## Results and runtime
experiment  epoch  train_loss  train_accuracy  val_loss  val_accuracy   gap_pp  runtime_seconds
     EXP01      3    1.190036        0.541667  1.304724      0.508333 3.333333        22.069716
     EXP02      3    1.263345        0.541667  1.333667      0.500000 4.166667        19.442629
     EXP03      3    0.382305        0.908333  0.556463      0.833333 7.500000        55.738051

Total experiment runtime: 97.25 seconds (training and epoch evaluation, excluding downloads and setup).
Winner: EXP03; best epoch: 3.
Test accuracy: 80.00%; macro F1: 0.7989; chance: 16.67%.

## Limitations
CPU and three-epoch budget restrict optimization. Small training subset and reduced resolution limit visual diversity and detail. Similar scenes may overlap.
