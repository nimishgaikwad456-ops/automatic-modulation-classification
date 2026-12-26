import numpy as np
import torch.nn as nn

MODS = ["BPSK", "QPSK", "8PSK", "16QAM"]

def make_signal(mod, snr_db, rng, n_sym=128, sps=8):
    if mod == "16QAM":
        levels = np.array([-3, -1, 1, 3])
        s = (rng.choice(levels, n_sym) + 1j*rng.choice(levels, n_sym)) / np.sqrt(10)
    else:
        M = {"BPSK": 2, "QPSK": 4, "8PSK": 8}[mod]
        s = np.exp(2j*np.pi*rng.integers(0, M, n_sym)/M)
    x = np.repeat(s, sps)
    x = x * np.exp(1j*rng.uniform(-np.pi/16, np.pi/16))
    std = np.sqrt(10**(-snr_db/10) / 2)
    x = x + std*(rng.standard_normal(x.size) + 1j*rng.standard_normal(x.size))
    x = x / np.sqrt(np.mean(np.abs(x)**2))
    return np.stack([x.real, x.imag]).astype(np.float32)

def block(i, o):
    return nn.Sequential(nn.Conv1d(i, o, 7, padding=3), nn.BatchNorm1d(o),
                         nn.ReLU(), nn.MaxPool1d(2))

def make_model():
    return nn.Sequential(block(2, 32), block(32, 64), block(64, 128),
                         nn.AdaptiveAvgPool1d(1), nn.Flatten(), nn.Linear(128, len(MODS)))