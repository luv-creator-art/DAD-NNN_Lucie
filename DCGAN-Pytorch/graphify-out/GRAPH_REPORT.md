# Graph Report - DCGAN-Pytorch  (2026-12-08)

## Corpus Check
- Corpus is ~1,978 words - fits in a single context window. You may not need a graph.

## Summary
- 177 nodes · 199 edges · 14 communities (10 shown, 4 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 6 edges (avg confidence: 0.87)
- Token cost: 39,146 input · 0 output

## Community Hubs (Navigation)
- DCGAN Model & Training
- README & Dependencies
- CelebA Config Params
- Gribouillis Config Params
- Gribouillis 1024 Config
- Gribouillis 256 Config
- CelebA Model Architecture
- Gribouillis 1024 Architecture
- Gribouillis 256 Architecture
- Gribouillis Architecture
- CelebA Dataset Loader
- MNIST Dataset Loader

## God Nodes (most connected - your core abstractions)
1. `model_params` - 11 edges
2. `model_params` - 11 edges
3. `model_params` - 11 edges
4. `model_params` - 11 edges
5. `train_params` - 9 edges
6. `train_params` - 9 edges
7. `train_params` - 9 edges
8. `train_params` - 9 edges
9. `CelebDataset` - 9 edges
10. `Python Dependencies (requirements.txt)` - 9 edges

## Surprising Connections (you probably didn't know these)
- `train()` --uses--> `CelebDataset`  [INFERRED]
  tools/train.py → dataset/celeb_dataset.py
- `train()` --uses--> `MnistDataset`  [INFERRED]
  tools/train.py → dataset/mnist_dataset.py
- `train()` --calls--> `Generator`  [EXTRACTED]
  tools/train.py → model/dcgan.py
- `train()` --calls--> `Discriminator`  [EXTRACTED]
  tools/train.py → model/dcgan.py
- `torch==1.11.0` --conceptually_related_to--> `DCGAN Implementation in PyTorch`  [INFERRED]
  requirements.txt → README.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Training configurations (mnist, mnist_colored, celeb)** — readme_config_mnist_yaml, readme_config_mnist_colored_yaml, config_celeb [EXTRACTED 1.00]
- **Quickstart setup and training flow** — readme_quickstart, requirements_python_dependencies, readme_config_mnist_yaml, readme_task_name_output [INFERRED 0.85]

## Communities (14 total, 4 thin omitted)

### Community 0 - "DCGAN Model & Training"
Cohesion: 0.12
Nodes (4): Discriminator, Generator, infer(), train()

### Community 1 - "README & Dependencies"
Cohesion: 0.11
Nodes (21): config/mnist_colored.yaml, config/mnist.yaml, Data Directory Structure (data/train|test/images/0-9), DCGAN (Deep Convolutional GAN), DCGAN Implementation in PyTorch, DCGAN Paper (arXiv 1511.06434), Video on DCGAN (YouTube), Best Model Checkpoints (discriminator and generator) (+13 more)

### Community 2 - "CelebA Config Params"
Cohesion: 0.12
Nodes (16): dataset_params, im_channels, im_ext, im_path, im_size, name, train_params, batch_size (+8 more)

### Community 3 - "Gribouillis Config Params"
Cohesion: 0.12
Nodes (15): dataset_params, im_channels, im_ext, im_path, im_size, name, train_params, batch_size (+7 more)

### Community 4 - "Gribouillis 1024 Config"
Cohesion: 0.12
Nodes (15): dataset_params, im_channels, im_ext, im_path, im_size, name, train_params, batch_size (+7 more)

### Community 5 - "Gribouillis 256 Config"
Cohesion: 0.12
Nodes (15): dataset_params, im_channels, im_ext, im_path, im_size, name, train_params, batch_size (+7 more)

### Community 6 - "CelebA Model Architecture"
Cohesion: 0.18
Nodes (11): model_params, discriminator_channels, discriminator_kernels, discriminator_paddings, discriminator_strides, generator_channels, generator_kernels, generator_output_paddings (+3 more)

### Community 7 - "Gribouillis 1024 Architecture"
Cohesion: 0.18
Nodes (11): model_params, discriminator_channels, discriminator_kernels, discriminator_paddings, discriminator_strides, generator_channels, generator_kernels, generator_output_paddings (+3 more)

### Community 8 - "Gribouillis 256 Architecture"
Cohesion: 0.18
Nodes (11): model_params, discriminator_channels, discriminator_kernels, discriminator_paddings, discriminator_strides, generator_channels, generator_kernels, generator_output_paddings (+3 more)

### Community 9 - "Gribouillis Architecture"
Cohesion: 0.18
Nodes (11): model_params, discriminator_channels, discriminator_kernels, discriminator_paddings, discriminator_strides, generator_channels, generator_kernels, generator_output_paddings (+3 more)

## Knowledge Gaps
- **10 isolated node(s):** `Video on DCGAN (YouTube)`, `Pytorch-VAE Data Preparation Guide`, `Data Directory Structure (data/train|test/images/0-9)`, `config/mnist_colored.yaml`, `torchvision==0.12.0` (+5 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 126 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DCGAN Implementation in PyTorch` connect `README & Dependencies` to `CelebA Config Params`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **What connects `Video on DCGAN (YouTube)`, `Pytorch-VAE Data Preparation Guide`, `Data Directory Structure (data/train|test/images/0-9)` to the rest of the system?**
  _10 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DCGAN Model & Training` be split into smaller, more focused modules?**
  _Cohesion score 0.11576354679802955 - nodes in this community are weakly interconnected._
- **Why does `CelebA / CelebFaces Dataset (img_align_celeba)` connect `CelebA Config Params` to `README & Dependencies`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Should `README & Dependencies` be split into smaller, more focused modules?**
  _Cohesion score 0.11428571428571428 - nodes in this community are weakly interconnected._
- **Why does `model_params` connect `CelebA Model Architecture` to `CelebA Config Params`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Should `CelebA Config Params` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._