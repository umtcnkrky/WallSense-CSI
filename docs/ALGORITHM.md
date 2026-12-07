# Experimental algorithm

The current demonstration uses amplitude-like subcarrier values.

1. Apply a short moving average per subcarrier.
2. Subtract each subcarrier's temporal median.
3. Calculate per-sample RMS variation across subcarriers.
4. Aggregate variation over the capture window.
5. Compare the metric with a user-selected threshold.

The output label is a heuristic signal-variation label, not a calibrated human-presence probability. Thresholds are dataset- and environment-dependent. Interference, people moving the transmitter/receiver, doors, fans and other environmental changes can trigger variation.
