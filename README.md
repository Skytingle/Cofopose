
# Cofopose: Conditional 2D Pose Estimation with Transformers

Official implementation of **"Cofopose: Conditional 2D Pose Estimation with Transformers"**, published in *Sensors* (2022). [[paper]](https://doi.org/10.3390/s22186821)

Cofopose is a two-stage approach to 2D human pose estimation. Rather than relying on heatmaps, it uses two transformers in sequence: a person-detection transformer that locates each person in the image, followed by a keypoint-detection transformer that regresses the body joints for each detected person. The design combines conditional cross-attention, a conditional DETR (DEtection TRansformer), and encoder-decoder blocks. Conditional cross-attention and a fine-tuned conditional DETR handle person detection, and encoder-decoders handle keypoint detection. The method was evaluated on the MS COCO and MPII benchmarks and improves on prior regression-based state-of-the-art results with less training.

> Note: verify the **Requirements** and **Usage** commands below against the actual code in this repository before relying on them.

## Method at a glance

- Two-stage: person detection transformer, then keypoint detection transformer.
- Conditional cross-attention plus fine-tuned conditional DETR for person detection.
- Transformer encoder-decoders for keypoint detection.
- 6 encoder layers, 6 decoder layers, 100 keypoint queries.
- Backbones used in the paper: ResNet-50, ResNet-101, ResNet-152, and HRNet-W32.

## Results

Headline numbers reported in the paper:

| Benchmark | Setting | Metric | Score |
|---|---|---|---|
| MS COCO (val) | HRNet-W32, 512x384 | AP | 74.2 |
| MS COCO (test-dev) | HRNet-W32, 512x384 | AP | 74.1 |
| MPII (val) | ResNet-101, 512x512, 75 epochs | PCKh@0.5 (Mean) | 90.1 |

On COCO val, Cofopose reaches 74.2 AP at 36 FPS, a competitive speed/accuracy trade-off. Full comparison tables and ablation studies are in the paper.

## Datasets

- **MS COCO**: used with the standard train/val/test-dev splits; pose annotations use 17 keypoints. Evaluated with mean Average Precision (AP) based on Object Keypoint Similarity (OKS).
- **MPII**: roughly 25k images and 40k people with 16 joint labels. Evaluated with PCKh@0.5.

Download each dataset from its official source and place it under a `data/` directory. The datasets are not included in this repository.


## Requirements

- Python 3.x
- PyTorch 1.10 with torchvision 0.11.1
- Additional packages listed in `requirements.txt`

Install everything with:

```
pip install -r requirements.txt
```

## Usage

All scripts are in the `tools/` directory, and experiment configuration files are in `experiments/`.

Training:

```
python tools/train.py --cfg experiments/mpii/hrnet/w32_256x256_adamw_lr1e-4.yaml
```

Evaluation:

```
python tools/test.py --cfg experiments/mpii/hrnet/w32_256x256_adamw_lr1e-4.yaml TEST.MODEL_FILE path/to/checkpoint.pth
```
## Pretrained models

### Trained checkpoints

Nine Cofopose checkpoints trained on MPII are attached to the
[latest release](https://github.com/Skytingle/Cofopose/releases/latest),
since each is between 170 and 320 MB. Download them into
`models/pytorch/pose_mpii/`:

| Checkpoint | Config (`experiments/mpii/transformer/`) | Backbone | Input | Epochs | PCKh@0.5 (Mean) |
|---|---|---|---|---|---|
| `cofopose_mpii_res50_256x256_50ep.pth` | `res50_256x256_adamw_lr1e-4.yaml` | ResNet-50 | 256x256 | 50 | 80.8 |
| `cofopose_mpii_res50_384x384_50ep.pth` | `res50_384x384_adamw_lr1e-4.yaml` | ResNet-50 | 384x384 | 50 | 86.3 |
| `cofopose_mpii_res50_512x512_50ep.pth` | `res50_512x512_adamw_lr1e-4.yaml` | ResNet-50 | 512x512 | 50 | 87.6 |
| `cofopose_mpii_res101_256x256_50ep.pth` | `res101_256x256_adamw_lr1e-4.yaml` | ResNet-101 | 256x256 | 50 | 83.9 |
| `cofopose_mpii_res101_384x384_50ep.pth` | `res101_384x384_adamw_lr1e-4.yaml` | ResNet-101 | 384x384 | 50 | 87.6 |
| `cofopose_mpii_res101_512x512_50ep.pth` | `res101_512x512_adamw_lr1e-4.yaml` | ResNet-101 | 512x512 | 50 | 88.6 |
| `cofopose_mpii_res101_512x512_75ep.pth` | `res101_512x512_adamw_lr1e-4.yaml` | ResNet-101 | 512x512 | 75 | 89.3 |
| `cofopose_mpii_res152_256x256_50ep.pth` | `res152_256x256_adamw_lr1e-4.yaml` | ResNet-152 | 256x256 | 50 | 84.8 |
| `cofopose_mpii_res152_384x384_50ep.pth` | `res152_384x384_adamw_lr1e-4.yaml` | ResNet-152 | 384x384 | 50 | 87.0 |

Scores are the best validation results recorded in the training logs of these
runs. They are 0.7 to 1.0 points below the corresponding ResNet-101 and
ResNet-152 entries in Table 2 of the paper. The higher-resolution ResNet-152
checkpoint here was trained at 384x384.

Not released: the COCO checkpoints and the HRNet-W32 MPII checkpoint.

### Backbone weights

Backbone weights belong to their original authors and are not redistributed
here.

- **HRNet-W32**, required by the `w32_*` configurations. Download
  `hrnetv2_w32_imagenet_pretrained.pth` from
  [HRNet-Image-Classification](https://github.com/HRNet/HRNet-Image-Classification)
  and place it at `models/pytorch/imagenet/`, which is where the five
  `w32_*` configs expect it.
- **ResNet-50, ResNet-101 and ResNet-152** need no download. `lib/models/backbone.py`
  obtains them through `torchvision.models`, which fetches and caches them
  on first use.

Evaluating a released checkpoint, for example:

```
python tools/test.py --cfg experiments/mpii/transformer/res101_512x512_adamw_lr1e-4.yaml TEST.MODEL_FILE models/pytorch/pose_mpii/cofopose_mpii_res101_512x512_75ep.pth
```

## Repository structure

- `tools/` — training, testing, and tracing scripts (`train.py`, `test.py`, `trace.py`)
- `experiments/` — configuration files for the different backbones and datasets
- `lib/` — model, dataset, and utility code
- `models/` — model definitions or pretrained backbones
- `log/`, `output/` — training logs and results

## Model settings (from the paper)

- Optimizer: AdamW
- Learning rate: 1e-5 for the ResNet backbone, 1e-4 elsewhere; weight decay 1e-4
- Input size: 384x288 or 512x384 for COCO; 384x384 or 512x512 for MPII
- Training: 50 epochs (75 in some runs), learning rate reduced by 10x after 40 epochs
- Augmentation: random rotation ([-40, 40]), random scaling ([0.7, 1.3]), flipping, and half-body augmentation

## Citation

If you use this code, please cite:

> Aidoo, E.; Wang, X.; Liu, Z.; Tenagyei, E.K.; Owusu-Agyemang, K.; Kodjiku, S.L.; Ejianya, V.N.; Aggrey, E.S.E.B. Cofopose: Conditional 2D Pose Estimation with Transformers. *Sensors* 2022, 22, 6821. https://doi.org/10.3390/s22186821

```bibtex
@article{aidoo2022cofopose,
  title   = {Cofopose: Conditional 2D Pose Estimation with Transformers},
  author  = {Aidoo, Evans and Wang, Xun and Liu, Zhenguang and Tenagyei, Edwin Kwadwo and Owusu-Agyemang, Kwabena and Kodjiku, Seth Larweh and Ejianya, Victor Nonso and Aggrey, Esther Stacy E. B.},
  journal = {Sensors},
  volume  = {22},
  pages   = {6821},
  year    = {2022},
  publisher = {MDPI},
  doi     = {10.3390/s22186821}
}
```

## Acknowledgements

Cofopose adapts code from several open-source projects, and we thank their
authors for making their work available.

| Project | Adapted here |
|---|---|
| [HRNet-Human-Pose-Estimation](https://github.com/HRNet/HRNet-Human-Pose-Estimation) | training, evaluation and dataset pipeline, configuration system, HRNet backbone |
| [DETR](https://github.com/facebookresearch/detr) | transformer encoder-decoder, Hungarian matcher, set-based criterion |
| [Deformable DETR](https://github.com/fundamentalvision/Deformable-DETR) | multi-scale deformable attention and its CUDA and CPU kernels |
| [Deformable-Convolution-V2-PyTorch](https://github.com/chengdazhi/Deformable-Convolution-V2-PyTorch) | parts of the deformable attention kernels |
| [Deformable-ConvNets](https://github.com/msracver/Deformable-ConvNets) | parts of the deformable attention kernels |
| [PRTR](https://github.com/mlpc-ucsd/PRTR) | the two-stage cascade structure this implementation follows |

The method additionally builds on conditional DETR for its conditional
cross-attention.

Copyright notices are retained in the headers of the individual source files.
See [NOTICE](./NOTICE) for the licence terms that apply to each.



  
