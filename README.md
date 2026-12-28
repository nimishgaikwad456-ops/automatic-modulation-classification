<!-- readme-templates:project -->
<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/liftoff-hero-dark.svg">
  <img alt="automatic-modulation-classification: CNN built with PyTorch that classifies BPSK, QPSK, 8PSK and 16QAM from simulated noisy I/Q signals, with a Streamlit demo. A rocket launch drawn like a long-exposure photograph, its trail curving over water. First command: git clone https://github.com/nimishgaikwad456-ops/automatic-modulation-classification.git" src="./assets/liftoff-hero-light.svg" width="100%">
</picture>
</p>

<p align="center"><b>automatic-modulation-classification</b> · CNN built with PyTorch that classifies BPSK, QPSK, 8PSK and 16QAM from simulated noisy I/Q signals, with a Streamlit demo.</p>

```bash
git clone https://github.com/nimishgaikwad456-ops/automatic-modulation-classification.git
```

<p align="center"><a href="#project-overview">Project overview</a> · <a href="#installation">Installation</a> · <a href="#technologies-used">Technologies used</a> · <a href="#project-structure">Project structure</a></p>

## Project overview

A 1D CNN in PyTorch that identifies BPSK, QPSK, 8PSK and 16QAM from simulated noisy I/Q signals.

## Installation

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/liftoff-plan-dark.svg">
  <img alt="The flight plan for installing: Clone (Get the code)." src="./assets/liftoff-plan-light.svg" width="100%">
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

## Results

About 93% accuracy at 0 dB SNR and 99-100% from 2 dB upwards.

## How to run

    pip install numpy matplotlib scikit-learn torch streamlit
    python train.py
    python -m streamlit run app.py
## Author

**Nimish Gaikwad**

Electronics and Telecommunication Engineering

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/liftoff-orbit-dark.svg">
  <img alt="Now go build something." src="./assets/liftoff-orbit-light.svg" width="100%">
</picture>
</p>
