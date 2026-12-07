"""Feature extraction and a transparent experimental motion score."""
from __future__ import annotations
import numpy as np

def moving_average(values: np.ndarray, window: int = 5) -> np.ndarray:
    values = np.asarray(values, dtype=float)
    if values.ndim != 2:
        raise ValueError("values must be a 2D [samples, subcarriers] array")
    if window < 1:
        raise ValueError("window must be >= 1")
    if window == 1 or len(values) < window:
        return values.copy()
    kernel = np.ones(window, dtype=float) / window
    return np.column_stack([
        np.convolve(values[:, i], kernel, mode="same")
        for i in range(values.shape[1])
    ])

def extract_features(amplitudes: np.ndarray, smoothing_window: int = 5):
    """Compute simple amplitude-variation features across subcarriers."""
    x = np.asarray(amplitudes, dtype=float)
    if x.ndim != 2 or x.shape[0] < 2 or x.shape[1] < 1:
        raise ValueError("amplitudes must have shape [at least 2 samples, subcarriers]")
    smoothed = moving_average(x, smoothing_window)
    # Remove each subcarrier's temporal median to reduce static offsets.
    centered = smoothed - np.median(smoothed, axis=0, keepdims=True)
    per_sample_energy = np.sqrt(np.mean(centered ** 2, axis=1))
    temporal_difference = np.diff(smoothed, axis=0, prepend=smoothed[[0], :])
    per_sample_delta = np.sqrt(np.mean(temporal_difference ** 2, axis=1))
    return {
        "smoothed": smoothed,
        "centered": centered,
        "variation": per_sample_energy,
        "delta": per_sample_delta,
        "variation_rms": float(np.sqrt(np.mean(per_sample_energy ** 2))),
        "delta_rms": float(np.sqrt(np.mean(per_sample_delta ** 2))),
    }

def motion_score(features: dict, threshold: float = 0.045) -> dict:
    """Return a heuristic score and label; score is not a probability."""
    if threshold <= 0:
        raise ValueError("threshold must be positive")
    value = float(features["variation_rms"])
    ratio = value / threshold
    score = float(np.clip(ratio / 2.0, 0.0, 1.0))
    return {
        "raw_metric": value,
        "score": score,
        "label": "Motion-like variation" if value >= threshold else "Low variation",
        "threshold": float(threshold),
    }
