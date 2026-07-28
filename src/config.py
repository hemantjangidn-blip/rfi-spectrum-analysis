"""
config.py

Central configuration file for the RFI Spectrum Analysis Toolkit.

This module contains all project-wide constants used during
data preprocessing, peak detection, visualization, and report
generation.

Author: <Your Name>
Project: RFI Spectrum Analysis Toolkit
"""

from pathlib import Path

# =============================================================================
# OBSERVATION CONFIGURATION
# =============================================================================

# Observation frequency range (MHz)
FREQUENCY_START = 10.0
FREQUENCY_STOP = 130.0

# Desired observation band (MHz)
BAND_START = 40.0
BAND_STOP = 120.0


# =============================================================================
# PREPROCESSING CONFIGURATION
# =============================================================================

# Percentile used for estimating the receiver noise floor
NOISE_FLOOR_PERCENTILE = 10

# Replace missing values before processing
HANDLE_MISSING_VALUES = True


# =============================================================================
# PEAK DETECTION CONFIGURATION
# =============================================================================

# Minimum height above the median spectrum (dB)
RFI_THRESHOLD_DB = 15.0

# Minimum prominence of detected peaks
PEAK_PROMINENCE = 3.0

# Minimum distance between neighbouring peaks
PEAK_DISTANCE = 5

# Number of strongest peaks to report
TOP_N_PEAKS = 10


# =============================================================================
# VISUALIZATION CONFIGURATION
# =============================================================================

# Figure quality
FIGURE_DPI = 300

# Figure size (width, height) in inches
FIGURE_SIZE = (12, 6)

# Plot colours
COLOR_MEAN = "#1f77b4"
COLOR_MAX_HOLD = "#ff7f0e"
COLOR_THRESHOLD = "#d62728"
COLOR_BAND = "#2ca02c"
COLOR_PEAKS = "#9467bd"

# Grid appearance
GRID_ALPHA = 0.30
GRID_LINESTYLE = "--"


# =============================================================================
# OUTPUT CONFIGURATION
# =============================================================================

OUTPUT_DIRECTORY = Path("outputs")

FULL_SPECTRUM_FIGURE = "spectrum.png"
BAND_COMPARISON_FIGURE = "comparison.png"
DYNAMIC_SPECTRUM_FIGURE = "heatmap.png"
POWER_HISTOGRAM_FIGURE = "histogram.png"
TOP_PEAKS_FIGURE = "top_peaks.png"

REPORT_FILENAME = "report.txt"


# =============================================================================
# KNOWN RFI REFERENCES
# =============================================================================

KNOWN_RFI_SOURCES = [
    {
        "name": "FM Broadcast",
        "start": 87.5,
        "end": 108.0,
    },
    {
        "name": "6 m Amateur Radio",
        "start": 50.0,
        "end": 54.0,
    },
]


# =============================================================================
# PROJECT INFORMATION
# =============================================================================

PROJECT_NAME = "RFI Spectrum Analysis Toolkit"
PROJECT_VERSION = "1.0.0"