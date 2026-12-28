<!-- readme-templates:project -->
<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/block-party-hero-dark.svg">
  <img alt="automatic-modulation-classification: CNN built with PyTorch that classifies BPSK, QPSK, 8PSK and 16QAM from simulated noisy I/Q signals, with a Streamlit demo. The name is built from bricks beside a blocky street concert, with a host on stage, an equaliser wall and a jumping crowd. 0 stars, 0 forks." src="./assets/block-party-hero-light.svg" width="100%">
</picture>
</p>

<p align="center"><b>automatic-modulation-classification</b> · CNN built with PyTorch that classifies BPSK, QPSK, 8PSK and 16QAM from simulated noisy I/Q signals, with a Streamlit demo.</p>

<p align="center"><a href="#project-overview">Project overview</a> · <a href="#installation">Installation</a> · <a href="#technologies-used">Technologies used</a> · <a href="#project-structure">Project structure</a> · <a href="#contributing">Contributing</a></p>

## Project overview

A 1D CNN in PyTorch that identifies BPSK, QPSK, 8PSK and 16QAM from simulated noisy I/Q signals.

## Installation

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/block-party-install-dark.svg">
  <img alt="The install steps as an obstacle course: Clone (Get the code)." src="./assets/block-party-install-light.svg" width="100%">
</picture>
</p>

```bash
git clone https://github.com/nimishgaikwad456-ops/automatic-modulation-classification.git
cd automatic-modulation-classification
```

## Technologies used

- Python

## Project structure

```text
automatic-modulation-classification/
├── app.py
├── common.py
├── Figure_1.png
├── Figure_2.png
├── Figure_3.png
├── model.pt
├── README.md
└── train.py
```

## Contributing

1. Fork the repository.
2. Create a branch for your change.
3. Commit and push it.
4. Open a pull request that says what changed and why.

## Results

About 93% accuracy at 0 dB SNR and 99-100% from 2 dB upwards.

## How to run

    pip install numpy matplotlib scikit-learn torch streamlit
    python train.py
    python -m streamlit run app.py

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/block-party-encore-dark.svg">
  <img alt="The whole crowd waving goodbye. Badge unlocked: You stayed for the encore." src="./assets/block-party-encore-light.svg" width="100%">
</picture>
</p>
