# RFI Spectrum Analysis Toolkit

A modular Python toolkit for analyzing **Radio Frequency Interference (RFI)** in radio astronomy spectrum observations. The toolkit loads spectrum datasets, preprocesses the observations, detects interference peaks, computes statistical summaries, generates publication-quality visualizations, and produces a comprehensive analysis report.

---

## Features

* Load and validate spectrum datasets from CSV files
* Automatic preprocessing of spectrum observations
* Adaptive RFI peak detection using **SciPy**
* Estimation of likely RFI signal sources
* Statistical analysis of the observed spectrum
* Publication-quality visualizations
* Automatic report generation
* Modular architecture for easy extension

---

## Project Structure

```text
rfi-spectrum-analysis/
│
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── models.py
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── peak_detection.py
│   ├── statistics.py
│   ├── visualization.py
│   ├── reporting.py
│   └── utils.py
│
├── sample_data/
│   └── sample.csv
│
├── outputs/
│
├── docs/
│
└── images/
```

---

## Processing Pipeline

```text
CSV Dataset
      │
      ▼
Data Loading
      │
      ▼
Preprocessing
      │
      ▼
Peak Detection
      │
      ▼
Statistical Analysis
      │
      ▼
Visualization
      │
      ▼
Report Generation
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/<username>/rfi-spectrum-analysis.git
cd rfi-spectrum-analysis
```

Create a virtual environment (recommended):

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Requirements

* Python 3.10 or later

Required libraries:

* NumPy
* Pandas
* SciPy
* Matplotlib

Install manually if needed:

```bash
pip install numpy pandas scipy matplotlib
```

---

## Usage

Run the toolkit from the command line by providing the path to a CSV dataset.

```bash
python main.py sample_data/sample.csv
```

You may also analyze any compatible spectrum dataset.

```bash
python main.py path/to/your_dataset.csv
```

---

## Output

After successful execution, the toolkit generates the following files inside the **outputs/** directory.

```text
outputs/
│
├── spectrum.png
├── comparison.png
├── heatmap.png
├── histogram.png
├── top_peaks.png
└── report.txt
```

---

## Generated Figures

### Mean Spectrum

Displays the averaged radio spectrum together with:

* Estimated noise floor
* Detection threshold
* Detected RFI peaks

---

### Observation Band Comparison

Highlights the configured observation band on the complete spectrum.

---

### Dynamic Spectrum

Heatmap showing spectral intensity across all observations.

---

### Power Distribution

Histogram illustrating the distribution of power values.

---

### Strongest RFI Peaks

Bar chart of the highest-power detected interference peaks.

---

## Report

The generated report contains:

* Dataset summary
* Spectrum statistics
* Peak detection summary
* Top detected RFI peaks
* Estimated signal sources
* Generated output files

---

## Configuration

Most analysis parameters can be adjusted in:

```text
src/config.py
```

Examples include:

* Frequency range
* Observation band
* Peak detection threshold
* Peak prominence
* Peak distance
* Number of reported peaks
* Figure settings
* Known RFI frequency ranges

---

## Architecture

The project follows a modular architecture where each component has a single responsibility.

| Module              | Responsibility                |
| ------------------- | ----------------------------- |
| `data_loader.py`    | Load and validate datasets    |
| `preprocessing.py`  | Prepare spectrum data         |
| `peak_detection.py` | Detect RFI peaks              |
| `statistics.py`     | Compute statistical summaries |
| `visualization.py`  | Generate plots                |
| `reporting.py`      | Create analysis report        |
| `utils.py`          | Shared helper utilities       |

---

## Example Workflow

```text
Load CSV
      │
      ▼
Preprocess Spectrum
      │
      ▼
Detect Peaks
      │
      ▼
Compute Statistics
      │
      ▼
Generate Figures
      │
      ▼
Generate Report
```

---

## Future Improvements

Possible extensions include:

* FITS file support
* Batch processing of multiple datasets
* Interactive Plotly visualizations
* PDF report generation
* Machine learning based RFI classification
* Command-line configuration options
* Automated unit testing

---

## License

This project is licensed under the MIT License.

---

## Author

Developed as a modular toolkit for Radio Frequency Interference (RFI) spectrum analysis in radio astronomy.
