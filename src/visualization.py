"""
visualization.py

Visualization utilities for the RFI Spectrum Analysis Toolkit.

This module generates publication-quality figures for spectrum
analysis, detected Radio Frequency Interference (RFI), and
statistical summaries.

Responsibilities
----------------
- Plot mean spectrum.
- Plot observation band comparison.
- Plot dynamic spectrum heatmap.
- Plot power histogram.
- Plot strongest detected RFI peaks.
- Save all figures.
- Return output file paths.

Author: <Your Name>
Project: RFI Spectrum Analysis Toolkit
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from src.config import (
    COLOR_MEAN,
    COLOR_BAND,
    COLOR_PEAKS,
    COLOR_THRESHOLD,
    FIGURE_DPI,
    FIGURE_SIZE,
    OUTPUT_DIRECTORY,
    FULL_SPECTRUM_FIGURE,
    BAND_COMPARISON_FIGURE,
    DYNAMIC_SPECTRUM_FIGURE,
    POWER_HISTOGRAM_FIGURE,
    TOP_PEAKS_FIGURE,
)

from src.models import (
    OutputFiles,
    PeakDetectionResult,
    PreprocessedData,
    StatisticsResult,
)


def _setup_plot_style() -> None:
    """
    Configure global matplotlib settings.
    """

    plt.style.use("default")

    plt.rcParams.update(
        {
            "figure.figsize": FIGURE_SIZE,
            "figure.dpi": FIGURE_DPI,
            "axes.grid": True,
            "grid.alpha": 0.30,
            "axes.titlesize": 16,
            "axes.labelsize": 13,
            "legend.fontsize": 11,
            "xtick.labelsize": 11,
            "ytick.labelsize": 11,
            "savefig.bbox": "tight",
        }
    )


def _save_figure(
    filename: str,
) -> Path:
    """
    Save the current matplotlib figure.

    Parameters
    ----------
    filename : str
        Output filename.

    Returns
    -------
    Path
        Path of saved figure.
    """

    output_directory = Path(
        OUTPUT_DIRECTORY
    )

    output_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    filepath = (
        output_directory
        / filename
    )

    plt.savefig(filepath)

    plt.close()

    return filepath


def _plot_mean_spectrum(
    data: PreprocessedData,
    peak_results: PeakDetectionResult,
) -> Path:
    """
    Plot the mean spectrum with detected RFI peaks.

    Parameters
    ----------
    data : PreprocessedData

    peak_results : PeakDetectionResult

    Returns
    -------
    Path
        Saved figure path.
    """

    plt.figure()

    plt.plot(
        data.frequency_axis,
        data.mean_spectrum,
        color=COLOR_MEAN,
        linewidth=1.5,
        label="Mean Spectrum",
    )

    plt.axhline(
        data.noise_floor,
        color=COLOR_BAND,
        linestyle="--",
        linewidth=1.5,
        label="Noise Floor",
    )

    plt.axhline(
        peak_results.threshold,
        color=COLOR_THRESHOLD,
        linestyle=":",
        linewidth=2,
        label="Detection Threshold",
    )

    if peak_results.peaks:

        frequencies = [
            peak.frequency
            for peak in peak_results.peaks
        ]

        powers = [
            peak.power
            for peak in peak_results.peaks
        ]

        plt.scatter(
            frequencies,
            powers,
            color=COLOR_PEAKS,
            s=50,
            zorder=3,
            label="Detected Peaks",
        )

    plt.title(
        "Mean Radio Spectrum"
    )

    plt.xlabel(
        "Frequency (MHz)"
    )

    plt.ylabel(
        "Power"
    )

    plt.legend()

    return _save_figure(
        "spectrum.png"
    )
def _plot_band_comparison(
    data: PreprocessedData,
) -> Path:
    """
    Plot the observation band highlighted on the
    complete spectrum.

    Parameters
    ----------
    data : PreprocessedData

    Returns
    -------
    Path
        Saved figure path.
    """

    plt.figure()

    plt.plot(
        data.frequency_axis,
        data.mean_spectrum,
        color=COLOR_MEAN,
        linewidth=1.5,
        label="Mean Spectrum",
    )

    plt.fill_between(
        data.frequency_axis,
        data.mean_spectrum,
        where=data.in_band_mask,
        alpha=0.30,
        color="green",
        label="Observation Band",
    )

    plt.title(
        "Observation Band Comparison"
    )

    plt.xlabel(
        "Frequency (MHz)"
    )

    plt.ylabel(
        "Power"
    )

    plt.legend()

    return _save_figure(
        "comparison.png"
    )


def _plot_dynamic_spectrum(
    data: PreprocessedData,
) -> Path:
    """
    Plot the dynamic spectrum heatmap.

    Parameters
    ----------
    data : PreprocessedData

    Returns
    -------
    Path
        Saved figure path.
    """

    plt.figure()

    plt.imshow(
        data.spectrum,
        aspect="auto",
        origin="lower",
        extent=[
            data.frequency_axis[0],
            data.frequency_axis[-1],
            0,
            data.spectrum.shape[0],
        ],
        interpolation="nearest",
    )

    plt.colorbar(
        label="Power"
    )

    plt.title(
        "Dynamic Spectrum"
    )

    plt.xlabel(
        "Frequency (MHz)"
    )

    plt.ylabel(
        "Observation Number"
    )

    return _save_figure(
        "heatmap.png"
    )


def _plot_power_histogram(
    data: PreprocessedData,
) -> Path:
    """
    Plot the distribution of spectrum power.

    Parameters
    ----------
    data : PreprocessedData

    Returns
    -------
    Path
        Saved figure path.
    """

    plt.figure()

    plt.hist(
        data.mean_spectrum,
        bins=50,
        edgecolor="black",
    )

    plt.title(
        "Power Distribution"
    )

    plt.xlabel(
        "Power"
    )

    plt.ylabel(
        "Frequency"
    )

    return _save_figure(
        "histogram.png"
    )
def _plot_top_peaks(
    peak_results: PeakDetectionResult,
) -> Path:
    """
    Plot the strongest detected RFI peaks.

    Parameters
    ----------
    peak_results : PeakDetectionResult

    Returns
    -------
    Path
        Saved figure path.
    """

    plt.figure()

    top_peaks = peak_results.top_peaks

    frequencies = [
        peak.frequency
        for peak in top_peaks
    ]

    powers = [
        peak.power
        for peak in top_peaks
    ]

    plt.bar(
        frequencies,
        powers,
        width=0.4,
        color=COLOR_PEAKS,
    )

    for peak in top_peaks:

        plt.text(
            peak.frequency,
            peak.power,
            f"{peak.frequency:.2f} MHz",
            rotation=90,
            ha="center",
            va="bottom",
            fontsize=8,
        )

    plt.title(
        f"Top {len(top_peaks)} RFI Peaks"
    )

    plt.xlabel(
        "Frequency (MHz)"
    )

    plt.ylabel(
        "Power"
    )

    return _save_figure(
        "top_peaks.png"
    )


def generate_all_figures(
    data: PreprocessedData,
    peak_results: PeakDetectionResult,
    statistics: StatisticsResult,
) -> OutputFiles:
    """
    Generate every visualization for the toolkit.

    Parameters
    ----------
    data : PreprocessedData

    peak_results : PeakDetectionResult

    statistics : StatisticsResult

    Returns
    -------
    OutputFiles
        Paths of all generated figures.
    """

    # statistics is reserved for future plot annotations
    _ = statistics

    _setup_plot_style()

    spectrum_plot = _plot_mean_spectrum(
        data,
        peak_results,
    )

    comparison_plot = _plot_band_comparison(
        data,
    )

    heatmap_plot = _plot_dynamic_spectrum(
        data,
    )

    histogram_plot = _plot_power_histogram(
        data,
    )

    top_peaks_plot = _plot_top_peaks(
        peak_results,
    )

    return OutputFiles(
        spectrum_plot=spectrum_plot,
        comparison_plot=comparison_plot,
        heatmap_plot=heatmap_plot,
        histogram_plot=histogram_plot,
        top_peaks_plot=top_peaks_plot,
    )