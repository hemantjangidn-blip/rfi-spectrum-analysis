"""
statistics.py

Statistical analysis utilities for the RFI Spectrum Analysis Toolkit.

This module computes descriptive statistics from the preprocessed
spectrum and detected RFI peaks. The resulting StatisticsResult
object provides quantitative information used by the visualization
and reporting modules.

Responsibilities
----------------
- Compute spectrum statistics.
- Compute peak statistics.
- Construct a StatisticsResult object.

Author: <Your Name>
Project: RFI Spectrum Analysis Toolkit
"""

from __future__ import annotations

import numpy as np

from src.models import (
    PeakDetectionResult,
    PreprocessedData,
    StatisticsResult,
)


def _compute_spectrum_statistics(
    data: PreprocessedData,
) -> dict[str, float | int]:
    """
    Compute descriptive statistics of the mean spectrum.

    Parameters
    ----------
    data : PreprocessedData
        Preprocessed spectrum.

    Returns
    -------
    dict
        Dictionary containing spectrum statistics.
    """

    mean_spectrum = data.mean_spectrum

    minimum_power = float(
        np.min(mean_spectrum)
    )

    maximum_power = float(
        np.max(mean_spectrum)
    )

    mean_power = float(
        np.mean(mean_spectrum)
    )

    median_power = float(
        np.median(mean_spectrum)
    )

    standard_deviation = float(
        np.std(mean_spectrum)
    )

    dynamic_range = (
        maximum_power - minimum_power
    )

    observation_count = int(
        data.spectrum.shape[0]
    )

    frequency_bins = int(
        data.spectrum.shape[1]
    )

    return {
        "minimum_power": minimum_power,
        "maximum_power": maximum_power,
        "mean_power": mean_power,
        "median_power": median_power,
        "standard_deviation": standard_deviation,
        "dynamic_range": dynamic_range,
        "observation_count": observation_count,
        "frequency_bins": frequency_bins,
    }


def _compute_peak_statistics(
    data: PreprocessedData,
    peak_results: PeakDetectionResult,
) -> dict[str, float | int]:
    """
    Compute statistics related to detected peaks.

    Parameters
    ----------
    data : PreprocessedData
        Preprocessed spectrum.

    peak_results : PeakDetectionResult
        Detected peak information.

    Returns
    -------
    dict
        Dictionary containing peak statistics.
    """

    total_peaks = len(
        peak_results.peaks
    )

    frequency_bins = (
        data.spectrum.shape[1]
    )

    peak_density = (
        total_peaks / frequency_bins
        if frequency_bins > 0
        else 0.0
    )

    if total_peaks > 0:

        in_band_percentage = (
            peak_results.in_band_count
            / total_peaks
        ) * 100.0

        out_band_percentage = (
            peak_results.out_band_count
            / total_peaks
        ) * 100.0

    else:

        in_band_percentage = 0.0
        out_band_percentage = 0.0

    return {
        "total_peaks": total_peaks,
        "peak_density": peak_density,
        "in_band_percentage": in_band_percentage,
        "out_band_percentage": out_band_percentage,
    }
    
def compute_statistics(
    data: PreprocessedData,
    peak_results: PeakDetectionResult,
) -> StatisticsResult:
    """
    Compute the complete statistical summary.

    Parameters
    ----------
    data : PreprocessedData
        Preprocessed spectrum.

    peak_results : PeakDetectionResult
        Peak detection results.

    Returns
    -------
    StatisticsResult
        Statistical summary of the dataset.
    """

    spectrum_stats = _compute_spectrum_statistics(
        data
    )

    peak_stats = _compute_peak_statistics(
        data,
        peak_results,
    )

    return StatisticsResult(
        observation_count=spectrum_stats[
            "observation_count"
        ],
        frequency_bins=spectrum_stats[
            "frequency_bins"
        ],
        minimum_power=spectrum_stats[
            "minimum_power"
        ],
        maximum_power=spectrum_stats[
            "maximum_power"
        ],
        mean_power=spectrum_stats[
            "mean_power"
        ],
        median_power=spectrum_stats[
            "median_power"
        ],
        standard_deviation=spectrum_stats[
            "standard_deviation"
        ],
        dynamic_range=spectrum_stats[
            "dynamic_range"
        ],
        total_peaks=peak_stats[
            "total_peaks"
        ],
        peak_density=peak_stats[
            "peak_density"
        ],
        in_band_peaks=peak_results.in_band_count,
        out_band_peaks=peak_results.out_band_count,
        in_band_percentage=peak_stats[
            "in_band_percentage"
        ],
        out_band_percentage=peak_stats[
            "out_band_percentage"
        ],
    )