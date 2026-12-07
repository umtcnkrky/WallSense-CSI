from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from core.simulator import generate_signal
from core.processing import extract_features, motion_score

st.set_page_config(page_title="WallSense-CSI", page_icon="📡", layout="wide")
st.title("📡 WallSense-CSI")
st.caption("Wi-Fi CSI sensing concept • simulation and offline analysis")

st.warning(
    "Concept prototype only: simulation data is synthetic. This application has "
    "not been validated for real-world human detection or through-wall sensing."
)

mode = st.sidebar.radio("Workspace", ["Simulation", "CSV analysis"])
st.sidebar.markdown("---")
st.sidebar.caption("No physical hardware is required for the simulation.")

def plot_series(t, values, title, ylabel="Amplitude"):
    fig, ax = plt.subplots(figsize=(10, 3.2))
    for idx in range(min(values.shape[1], 8)):
        ax.plot(t, values[:, idx], linewidth=0.9, alpha=0.75, label=f"SC {idx}")
    ax.set_title(title)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel(ylabel)
    ax.grid(alpha=0.2)
    if values.shape[1] <= 8:
        ax.legend(ncol=4, fontsize=8)
    fig.tight_layout()
    return fig

if mode == "Simulation":
    st.subheader("Synthetic CSI-like signal simulator")
    c1, c2, c3 = st.columns(3)
    with c1:
        moving = st.toggle("Simulate motion", value=True)
        duration = st.slider("Duration (seconds)", 5, 60, 20)
    with c2:
        noise = st.slider("Noise level", 0.0, 0.12, 0.035, 0.005)
        multipath = st.slider("Multipath variation", 0.0, 1.0, 0.25, 0.05)
    with c3:
        attenuation = st.slider("Illustrative attenuation", 0.0, 0.9, 0.15, 0.05)
        threshold = st.slider("Detector threshold", 0.005, 0.15, 0.045, 0.005)

    if st.button("Generate simulation", type="primary"):
        t, amp = generate_signal(
            duration_s=duration, motion=moving, noise_level=noise,
            multipath=multipath, attenuation=attenuation, seed=None
        )
        feat = extract_features(amp)
        result = motion_score(feat, threshold)
        st.session_state["sim_data"] = (t, amp, feat, result)

    if "sim_data" in st.session_state:
        t, amp, feat, result = st.session_state["sim_data"]
        a, b, c = st.columns(3)
        a.metric("Heuristic status", result["label"])
        b.metric("Variation metric", f'{result["raw_metric"]:.4f}')
        c.metric("Illustrative score", f'{result["score"]*100:.0f}/100')
        st.caption("The score is a normalized heuristic indicator, not a probability of human presence.")
        st.pyplot(plot_series(t, amp, "Synthetic subcarrier amplitude"))
        fig, ax = plt.subplots(figsize=(10, 2.5))
        ax.plot(t, feat["variation"], label="Temporal variation")
        ax.axhline(result["threshold"], linestyle="--", label="Threshold")
        ax.set_xlabel("Time (s)")
        ax.set_ylabel("Variation")
        ax.grid(alpha=0.2)
        ax.legend()
        fig.tight_layout()
        st.pyplot(fig)
        out = pd.DataFrame(amp, columns=[f"subcarrier_{i}" for i in range(amp.shape[1])])
        out.insert(0, "timestamp", t)
        st.download_button("Download synthetic CSV", out.to_csv(index=False).encode(), "wallsense_synthetic.csv", "text/csv")

else:
    st.subheader("Offline CSV analysis")
    st.write("Upload numeric subcarrier amplitude data. This simplified CSV format is not a universal raw CSI format.")
    uploaded = st.file_uploader("Choose CSV", type=["csv"])
    threshold = st.slider("Detector threshold", 0.005, 0.15, 0.045, 0.005, key="csv_threshold")
    if uploaded:
        df = pd.read_csv(uploaded)
        numeric = df.select_dtypes(include=[np.number])
        time_col = "timestamp" if "timestamp" in numeric.columns else None
        sub_cols = [c for c in numeric.columns if c != time_col]
        if len(sub_cols) < 1 or len(numeric) < 2:
            st.error("CSV must contain at least two rows and one numeric subcarrier column.")
        else:
            amp = numeric[sub_cols].to_numpy(dtype=float)
            if not np.isfinite(amp).all():
                st.error("CSV contains missing or non-finite numeric values.")
            else:
                t = numeric[time_col].to_numpy() if time_col else np.arange(len(amp))
                feat = extract_features(amp)
                result = motion_score(feat, threshold)
                a, b, c = st.columns(3)
                a.metric("Heuristic status", result["label"])
                b.metric("Variation metric", f'{result["raw_metric"]:.4f}')
                c.metric("Illustrative score", f'{result["score"]*100:.0f}/100')
                st.pyplot(plot_series(t, amp, "Uploaded subcarrier amplitude"))
                st.info("Interpretation is exploratory. A high score can also be caused by interference, device movement, or environmental changes.")

st.markdown("---")
st.caption("WallSense-CSI • Research concept • No real-world detection claims")
