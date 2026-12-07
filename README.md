# WallSense-CSI

**Wi-Fi CSI Sensing — Simulation & Offline Analysis Concept**

WallSense-CSI is an open-source software concept for exploring how Channel State Information (CSI) from Wi-Fi links can be processed for coarse motion and presence sensing.

> **Important:** This repository currently contains a software simulation and offline-analysis prototype only. It does not detect real people, does not see through walls, and has not been validated with physical hardware. Simulation output is synthetic and must never be presented as real-world detection performance.

## What it includes

- Synthetic CSI-like signal generation with configurable motion, noise, multipath and wall attenuation parameters.
- A signal-processing pipeline (amplitude extraction, smoothing, feature calculation).
- A transparent threshold-based motion indicator.
- A Streamlit dashboard with live simulation, plots and CSV export.
- Offline CSV analysis for compatible CSI-like datasets.
- Unit tests and technical documentation.
- A future hardware-adapter interface placeholder; no hardware support is claimed yet.

## Quick start (Windows)

1. Install Python 3.10 or newer.
2. Extract this repository.
3. Open PowerShell in the project folder.
4. Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

6. Launch the dashboard:

```powershell
streamlit run app/dashboard.py
```

Your browser should open the local dashboard.

## Dashboard modes

### Simulation
Creates synthetic CSI-like subcarrier amplitude samples. Use the controls to change motion state, noise, multipath and attenuation. The dashboard reports an algorithmic motion score, not a verified human-presence probability.

### CSV analysis
Upload a CSV with one row per sample. The minimum supported format is:

```csv
timestamp,subcarrier_0,subcarrier_1,subcarrier_2
0.00,1.02,0.98,1.01
0.05,1.03,1.00,1.02
```

`timestamp` is optional. Every other numeric column is treated as a subcarrier amplitude series. This is a simplified interchange format, not a universal raw CSI format. Vendor-specific raw CSI must first be decoded into numeric subcarrier values.

## Project status

| Capability | Status |
|---|---|
| Synthetic signal simulation | Implemented |
| Offline CSV analysis | Implemented |
| Threshold-based motion score | Experimental |
| Real ESP32 CSI ingestion | Not implemented |
| Through-wall performance | Not tested |
| Human identity / imaging | Not a goal |

## Technical notes

Real CSI is complex-valued channel data, often represented as in-phase (I) and quadrature (Q) components per subcarrier and antenna pair. This prototype uses simplified amplitude-like arrays to make the signal-processing workflow understandable. It is not a substitute for a chipset-specific CSI parser.

The current detector uses changes in normalized subcarrier amplitude and a configurable threshold. It is intentionally simple and explainable. Reliable presence sensing would require real datasets, calibration, validation across rooms and materials, and careful evaluation of false positives/negatives.

## Safety and privacy

Use any future hardware implementation only in spaces you own or where occupants have given informed consent. This project is designed for coarse motion/presence research, not identification, surveillance, or reconstruction of people.

## Development

Run tests:

```powershell
python -m unittest discover -s tests -v
```

## License

Apache-2.0. See [LICENSE](LICENSE).
