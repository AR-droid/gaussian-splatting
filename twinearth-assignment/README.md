# TwinEarth.ai Round 1: 3D Gaussian Splatting run

A training run of the official 3D Gaussian Splatting code on the Tanks and Temples `train` scene.

## Setup

Kaggle notebook, Tesla T4 (one GPU used), CUDA 13.0, PyTorch 2.11.0+cu130.

## Results (7,000 iterations, 38 held-out views)

| PSNR (dB) | SSIM | LPIPS | Gaussians | Training time |
| --- | --- | --- | --- | --- |
| 19.76 | 0.722 | 0.316 | 745,663 | 8.5 min |

![Ground truth (left) and render (right)](results/comparison.png)

## Files

- `gaussian_splatting_kaggle.ipynb`: the notebook as run, with outputs
- `results/render_test_views.mp4`: the 38 held-out renders as a short video
- `results/results.json`: metrics from `metrics.py`
- `results/comparison.png`: three views beside ground truth
- `scripts/make_video.py`: builds a smoother video from all renders (not part of the run above)

## Build fix

On this setup, pip's isolated build could not see PyTorch, so the CUDA extensions were installed with
`--no-build-isolation`. The notebook also adds `<cfloat>` and `<cstdint>` includes as a precaution.

The code in the rest of this repository is the work of the original authors; see `LICENSE.md`.
