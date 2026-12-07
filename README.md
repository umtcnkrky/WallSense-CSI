\# WallSense-CSI



<p align="center">

&#x20; <img src="assets/wallsense-logo.png" alt="WallSense-CSI Logo" width="700">

</p>



\### Wi-Fi CSI Sensing — Simulation \& Offline Analysis



An experimental open-source project exploring Wi-Fi Channel State Information (CSI), signal processing, and motion analysis through software simulation.



<p align="center">

&#x20; <img src="assets/dashboard-preview.png" alt="WallSense-CSI Main Dashboard" width="850">

</p>



<p align="center">

&#x20; <strong>Main Dashboard</strong>

</p>



\---



\## Overview



WallSense-CSI is a software-based research concept designed to demonstrate how CSI-like signal data can be generated, processed, and analyzed.



The project provides a simulation environment for exploring signal variations, noise, multipath effects, and basic motion indicators without requiring physical hardware.



\*\*Important:\*\* This project currently uses synthetic data only. It does not perform real human detection, does not demonstrate through-wall sensing, and has not been validated with physical Wi-Fi hardware.



\## Features



\- Synthetic CSI-like signal generation

\- Configurable motion simulation

\- Noise and multipath simulation

\- Illustrative signal attenuation parameters

\- Signal smoothing and feature extraction

\- Experimental threshold-based motion scoring

\- CSV upload and offline analysis

\- Interactive Streamlit dashboard

\- Signal visualization and CSV export

\- Basic automated tests



\## Simulation Preview



<p align="center">

&#x20; <img src="assets/simulation-preview.png" alt="WallSense-CSI Signal Simulation" width="850">

</p>



<p align="center">

&#x20; <strong>Signal Simulation Interface</strong>

</p>



\---



\## Getting Started



\### Requirements



\- Python 3.10 or newer

\- pip

\- Windows, Linux, or macOS



\### 1. Clone the repository



```bash

git clone https://github.com/umtcnkrky/WallSense-CSI.git

cd WallSense-CSI

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



\### 3. Activate the environment



\*\*Windows PowerShell:\*\*



```powershell

.\\\\\\\\.venv\\\\\\\\Scripts\\\\\\\\Activate.ps1

```



\*\*Linux / macOS:\*\*



```bash

source .venv/bin/activate

```



\### 4. Install dependencies



```bash

python -m pip install -r requirements.txt

```



\### 5. Launch the application



```bash

python -m streamlit run app/dashboard.py

```



The dashboard will open in your web browser.



\---



\## How It Works



The current prototype follows a simplified processing workflow:



1\. \*\*Signal Generation:\*\* Creates synthetic CSI-like amplitude samples.

2\. \*\*Simulation:\*\* Applies configurable motion, noise, multipath, and attenuation effects.

3\. \*\*Signal Processing:\*\* Smooths and analyzes signal variations.

4\. \*\*Feature Extraction:\*\* Calculates variation-based indicators.

5\. \*\*Motion Scoring:\*\* Applies an experimental threshold-based algorithm.

6\. \*\*Visualization:\*\* Displays the results through an interactive dashboard.



All generated signals are synthetic and intended for software experimentation.



\---



\## CSV Analysis



The application supports offline analysis of compatible CSV files.



Example format:



```csv

timestamp,subcarrier\\\\\\\_0,subcarrier\\\\\\\_1,subcarrier\\\\\\\_2

0.00,1.02,0.98,1.01

0.05,1.03,1.00,1.02

0.10,1.08,0.97,1.05

```



The timestamp column is optional. Other numeric columns are interpreted as subcarrier amplitude values.



This is a simplified input format, not a universal raw CSI format.



\---



\## Project Structure



```text

WallSense-CSI/

│

├── app/

│   └── dashboard.py

│

├── core/

│   ├── simulator.py

│   └── processing.py

│

├── data/

│   └── sample/

│       └── synthetic\\\\\\\_motion\\\\\\\_demo.csv

│

├── docs/

│   ├── ARCHITECTURE.md

│   ├── ALGORITHM.md

│   ├── HARDWARE.md

│   └── LIMITATIONS.md

│

├── assets/

│   ├── dashboard-preview.png

│   └── simulation-preview.png

│

├── tests/

│   └── test\\\\\\\_processing.py

│

├── requirements.txt

├── README.md

└── LICENSE

```



\---



\## Hardware Compatibility



No additional hardware is required to run the current software prototype.



Future development may explore integration with CSI-capable Wi-Fi chipsets and devices. However, no hardware integration or compatibility is currently claimed or validated.



\---



\## Limitations



\- No real-time CSI acquisition.

\- No physical Wi-Fi hardware integration.

\- No validated human-presence detection.

\- No verified through-wall sensing capability.

\- Synthetic signals do not represent measured real-world performance.

\- Motion scoring is experimental and threshold-based.



The project is a software simulation and research concept, not a finished sensing or surveillance system.



\---



\## Roadmap



\- \[x] Initial software prototype

\- \[x] Synthetic CSI-like signal simulator

\- \[x] Signal processing pipeline

\- \[x] Interactive dashboard

\- \[x] Offline CSV analysis

\- \[x] Project documentation

\- \[ ] Improved signal-processing methods

\- \[ ] More simulation scenarios

\- \[ ] Expanded automated testing

\- \[ ] Future CSI hardware integration research



\---



\## Contributing



Contributions, suggestions, and research discussions are welcome.



If you have ideas for improving the simulation, signal-processing pipeline, or documentation, feel free to open an issue or submit a pull request.



\## License



This project is licensed under the Apache License 2.0. See the \[LICENSE](LICENSE) file for details.



\## Author



\*\*Umutcan Karakaya\*\*



GitHub: \[@umtcnkrky](https://github.com/umtcnkrky)



\---



<p align="center">

&#x20; <strong>WallSense-CSI</strong><br>

&#x20; Exploring Wi-Fi CSI through simulation and signal processing.

</p>

