import numpy as np, torch, streamlit as st, matplotlib.pyplot as plt
from common import *

model = make_model()
model.load_state_dict(torch.load("model.pt", map_location="cpu"))
model.eval()

st.title("Automatic Modulation Classifier")
mod = st.selectbox("Modulation", MODS)
db = st.slider("SNR (dB)", -10, 20, 10)
x = make_signal(mod, db, np.random.default_rng())
with torch.no_grad():
    p = model(torch.tensor(x)[None]).softmax(1)[0]

fig, ax = plt.subplots()
ax.scatter(x[0], x[1], s=4); ax.axis("equal")
st.pyplot(fig)
st.write(f"Prediction: **{MODS[int(p.argmax())]}** ({p.max().item():.0%})")