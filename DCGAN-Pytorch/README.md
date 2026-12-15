# Projet 1 : Gribouillis GAN

Ce dossier contient le code de mon réseau de neurones qui gribouille. C'est un **DCGAN** (Deep Convolutional Generative Adversarial Network) que j'ai entraîné **de zéro**, uniquement avec les 70 gribouillis que j'ai récoltés en classe.

- Code d'origine : [DCGAN-Pytorch d'ExplainingAI](https://github.com/explainingai-code/DCGAN-Pytorch), d'après la vidéo [DCGAN explained](https://www.youtube.com/watch?v=672YP9k6Xws). Le README d'origine, en anglais, se trouve plus bas.
- Le détail de chaque essai, avec les images, est dans le [journal de bord](../MonProjetRecherches%20-%20Lucie.md).


## Principe

Deux réseaux de neurones s'affrontent :
- le **générateur** (le faussaire) invente des gribouillis à partir de 100 nombres tirés au hasard ;
- le **discriminateur** (le détective) essaie de distinguer les vrais gribouillis des faux.

Chacun progresse grâce à l'autre.

## Ce que j'ai modifié

| Fichier | Modification |
|---|---|
| `data/gribouillis/` | Mon dataset : 70 gribouillis scannés et recadrés |
| `config/gribouillis*.yaml` | Mes fichiers de réglages, un par expérience (taille d'image, taille des réseaux, nombre de tours, vitesses d'apprentissage) |
| `dataset/celeb_dataset.py` | Passage en noir et blanc et variations aléatoires des images |
| `tools/train.py` | Deux vitesses d'apprentissage séparées (générateur et discriminateur), une image par sauvegarde, utilisation de la puce graphique du Mac (MPS), DiffAugment |
| `model/diffaugment.py` | DiffAugment (nouveau) : modifie un peu les images au hasard pour que le discriminateur ne les apprenne pas par cœur |
| `model/dcgan.py` | Option de normalisation spectrale dans le discriminateur |

## Les expériences

| Config | Dossier de résultats | Taille |
|---|---|---|
| `gribouillis.yaml` (1ère version : couleur, puis noir et blanc, puis tests 1 et 2) | `task_gribouillis`, `task_gribouillis_nb`, `task_gribouillis_nb_test1`, `task_gribouillis_nb_test2` | 64 px |
| `gribouillis.yaml` (version actuelle) | `task_gribouillis_nb_imageseule` | 128 px |
| `gribouillis_1024.yaml` | `task_gribouillis_nb_1024` | 1024 px ne marche pas |
| `gribouillis_diffaug.yaml` | `task_gribouillis_nb_128_diffaug` | 128 px |
| `gribouillis_sn.yaml` | `task_gribouillis_nb_128_sn` | 128 px |
| `gribouillis_256.yaml` | `task_gribouillis_nb_256` | 256 px meilleur résultat |

## Lancer un entraînement

```bash
cd DCGAN-Pytorch
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m tools.train --config config/gribouillis_256.yaml
```

Les images générées apparaissent dans `task_.../samples/`. Les poids du modèle (`.pth`) ne sont pas sur GitHub, car ils sont trop lourds.

<img src="task_gribouillis_nb_256/samples/313.png" alt="Résultat 256 px" width="250">

---

*README d'origine (ExplainingAI) :*

DCGAN Implementation in PyTorch
========

This repository implements training and inference methods of DCGAN on mnist as well as celeb faces dataset

[Paper](https://arxiv.org/pdf/1511.06434.pdf) </br>
[Video on DCGAN](https://www.youtube.com/watch?v=672YP9k6Xws) </br>

## Sample Output after training on MNIST
<img src="https://github.com/explainingai-code/DCGAN-Pytorch/assets/144267687/725b9a71-2090-4a66-880e-1fe79a21ee31" width="200">
<img src="https://github.com/explainingai-code/DCGAN-Pytorch/assets/144267687/61c7d44a-5e4b-46d1-9807-52778441a626" width="200">

## Sample Output after training on CelebFaces Dataset
<img src="https://github.com/explainingai-code/DCGAN-Pytorch/assets/144267687/a07d2a5f-04a1-49f9-b3bc-0577b68b0565" width="200">

## Data preparation
For setting up the mnist dataset:
Follow - https://github.com/explainingai-code/Pytorch-VAE#data-preparation

The directory structure should look like this
```
$REPO_ROOT
    -> data
        -> train
            -> images
                -> 0
                    *.png
                -> 1
                ...
                -> 9
                    *.png
        -> test
            -> images
                -> 0
                    *.png
                ...
    -> dataset
    -> tools
        
```
For setting up the celeb dataset:
* Simple Download the images from [here](https://mmlab.ie.cuhk.edu.hk/projects/CelebA.html) -> Downloads -> Align&Cropped Images
* Download the `img_align_celeba.zip` file from drive link
* Extract it under the root directory of the repo
* $REPO_ROOT -> img_align_celeba/*.jpg files
        

# Quickstart
* Create a new conda environment with python 3.8 then run below commands
* ```git clone https://github.com/explainingai-code/DCGAN-Pytorch.git```
* ```cd DCGAN-Pytorch```
* ```pip install -r requirements.txt```
* ```python -m tools.train --config config/mnist.yaml``` for training and saving inference samples on mnist

## Configuration
* ```config/mnist.yaml``` -  For mnist
* ```config/mnist_colored.yaml``` -  For mnist colored images
* ```config/celeb.yaml``` -  For training on celeb dataset


## Output 
Outputs will be saved according to the configuration present in yaml files.

For every run a folder of ```task_name``` key in config will be created 
* Best Model checkpoints(discriminator and generator) in ```task_name``` directory
* Generated samples saved in ```task_name/samples``` 





