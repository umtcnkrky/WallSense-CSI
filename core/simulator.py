"""Synthetic CSI-like amplitude generator. Output is not measured radio data."""
from __future__ import annotations
import numpy as np

def generate_signal(
    duration_s: float = 20.0,
    sample_rate_hz: float = 20.0,
    subcarriers: int = 30,
    motion: bool = True,
    noise_level: float = 0.035,
    multipath: float = 0.25,
    attenuation: float = 0.15,
    seed: int | None = None,
):
    """Return (timestamps, amplitudes[n_samples, n_subcarriers]).

    The model is deliberately illustrative: a static channel baseline plus
    low-frequency motion modulation, multipath-like variation and noise.
    """
    if duration_s <= 0 or sample_rate_hz <= 0 or subcarriers < 3:
        raise ValueError("duration/sample rate must be positive and subcarriers >= 3")
    if noise_level < 0 or multipath < 0 or not 0 <= attenuation <= 1:
        raise ValueError("noise/multipath must be >= 0 and attenuation must be in [0, 1]")
    rng = np.random.default_rng(seed)
    n = max(2, int(duration_s * sample_rate_hz))
    t = np.arange(n, dtype=float) / sample_rate_hz
    k = np.arange(subcarriers, dtype=float)[None, :]

    baseline = 1.0 + 0.10 * np.sin(0.17 * k) + 0.04 * np.cos(0.31 * k)
    slow_drift = 0.015 * np.sin(2 * np.pi * 0.08 * t[:, None] + 0.12 * k)
    multipath_term = multipath * 0.035 * np.sin(
        2 * np.pi * (0.22 + 0.006 * k) * t[:, None] + 0.4 * k
    )
    if motion:
        # Attenuation reduces the illustrative motion component; it is not a
        # physical wall/material propagation model.
        envelope = (1.0 - attenuation) * (
            0.10 * np.sin(2 * np.pi * 0.85 * t[:, None] + 0.2 * k)
            + 0.045 * np.sin(2 * np.pi * 1.35 * t[:, None] + 0.5 * k)
        )
    else:
        envelope = np.zeros((n, subcarriers))
    noise = rng.normal(0.0, noise_level, size=(n, subcarriers))
    amplitudes = baseline + slow_drift + multipath_term + envelope + noise
    return t, np.maximum(amplitudes, 0.01)
