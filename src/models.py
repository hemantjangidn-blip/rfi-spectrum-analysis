"""
models.py

Data models used throughout the RFI Spectrum Analysis Toolkit.

These dataclasses define the objects exchanged between different
processing stages, providing a clear and type-safe interface.

Author: <Your Name>
Project: RFI Spectrum Analysis Toolkit
"""

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd


# =============================================================================
# PREPROCESSING OUTPUT
# =============================================================================

@dataclass(frozen=True)
class PreprocessedData:
    """
    Container for the preprocessed spectrum data.
    """

    raw_dataframe: pd.DataFrame

    spectrum: np.ndarray

    frequency_axis: np.ndarray

    mean_spectrum: np.ndarray

    max_hold_spectrum: np.ndarray

    noise_floor: float

    median_level: float

    in_band_mask: np.ndarray

    out_band_mask: np.ndarray


# =============================================================================
# PEAK INFORMATION
# =============================================================================

@dataclass(frozen=True)
class Peak:
    """
    Represents one detected RFI peak.
    """

    index: int

    frequency: float

    power: float

    prominence: float

    in_band: bool
    
    estimated_source: str | None = None


# =============================================================================
# PEAK DETECTION OUTPUT
# =============================================================================

@dataclass(frozen=True)
class PeakDetectionResult:
    """
    Results obtained from the RFI peak detection stage.
    """

    threshold: float

    peaks: list[Peak]

    top_peaks: list[Peak]

    in_band_count: int

    out_band_count: int


# =============================================================================
# STATISTICAL ANALYSIS OUTPUT
# =============================================================================

@dataclass(frozen=True)
class StatisticsResult:
    """
    Statistical summary of the analysed spectrum.
    """

    observation_count: int

    frequency_bins: int

    minimum_power: float

    maximum_power: float

    mean_power: float

    median_power: float

    standard_deviation: float

    dynamic_range: float

    total_peaks: int

    peak_density: float

    in_band_peaks: int

    out_band_peaks: int

    in_band_percentage: float

    out_band_percentage: float


# =============================================================================
# GENERATED OUTPUT FILES
# =============================================================================

@dataclass(frozen=True)
class OutputFiles:
    """
    Paths to generated visualization files.
    """

    spectrum_plot: Path
    comparison_plot: Path
    heatmap_plot: Path
    histogram_plot: Path
    top_peaks_plot: Path