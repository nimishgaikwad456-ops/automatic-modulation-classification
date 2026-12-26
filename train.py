import numpy as np, matplotlib.pyplot as plt, torch
from sklearn.model_selection import train_test_split
from sklearn.metrics import ConfusionMatrixDisplay
from common import *

rng = np.random.default_rng(0)

# 1. Check constellations
fig, ax = plt.subplots(1, 4, figsize=(16, 4))
for a, m in zip(ax, MODS):
    i, q = make_signal(m, 20, rng)
    a.scatter(i, q, s=4); a.set_title(m); a.axis("equal")
plt.show()

# 2. Build dataset
X, y, snr = [], [], []
for label, m in enumerate(MODS):
    for db in range(-10, 21, 2):
        for _ in range(500):
            X.append(make_signal(m, db, rng)); y.append(label); snr.append(db)
X, y, snr = np.array(X), np.array(y), np.array(snr)

train, rest = train_test_split(np.arange(len(y)), test_size=0.3, stratify=y, random_state=1)
val, test = train_test_split(rest, test_size=0.5, stratify=y[rest], random_state=1)

# 3. Train
device = "cuda" if torch.cuda.is_available() else "cpu"
model = make_model().to(device)
opt = torch.optim.Adam(model.parameters(), lr=1e-3)
loss_fn = torch.nn.CrossEntropyLoss()

def predict(idx):
    model.eval()
    with torch.no_grad():
        out = [model(torch.tensor(X[b]).to(device)).argmax(1).cpu()
               for b in np.array_split(idx, len(idx)//256 + 1)]
    return torch.cat(out).numpy()

for epoch in range(15):
    model.train()
    for b in np.array_split(rng.permutation(train), len(train)//128):
        loss = loss_fn(model(torch.tensor(X[b]).to(device)), torch.tensor(y[b]).to(device))
        opt.zero_grad(); loss.backward(); opt.step()
    print(epoch + 1, "val accuracy:", (predict(val) == y[val]).mean())

torch.save(model.state_dict(), "model.pt")

# 4. Evaluate
pred = predict(test)
levels = np.unique(snr)
acc = [(pred[snr[test] == d] == y[test][snr[test] == d]).mean() for d in levels]
plt.plot(levels, acc, "o-"); plt.xlabel("SNR (dB)"); plt.ylabel("Accuracy"); plt.grid(); plt.show()
ConfusionMatrixDisplay.from_predictions(y[test], pred, display_labels=MODS); plt.show()