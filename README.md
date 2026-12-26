# Automatic Modulation Classification

A 1D CNN in PyTorch that identifies BPSK, QPSK, 8PSK and 16QAM from simulated noisy I/Q signals.

## Results
About 93% accuracy at 0 dB SNR and 99-100% from 2 dB upwards.

## How to run
    pip install numpy matplotlib scikit-learn torch streamlit
    python train.py
    python -m streamlit run app.py
