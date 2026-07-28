"""
reporting.py

Report generation utilities for the RFI Spectrum Analysis Toolkit.

This module creates a comprehensive text report summarizing the
results of spectrum preprocessing, peak detection, statistical
analysis, and generated visualizations.

Responsibilities
----------------
- Generate a human-readable analysis report.
- Summarize dataset information.
- Summarize spectrum statistics.
- Summarize detected RFI peaks.
- List generated output files.

Author: <Your Name>
Project: RFI Spectrum Analysis Toolkit
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from src.config import (
    BAND_START,
    BAND_STOP,
    FREQUENCY_START,
    FREQUENCY_STOP,
    OUTPUT_DIRECTORY,
    REPORT_FILENAME,
)

from src.models import (
    OutputFiles,
    PeakDetectionResult,
    PreprocessedData,
    StatisticsResult,
)


def _write_project_information(
    lines: list[str],
) -> None:
    """
    Write project information to the report.
    """

    lines.extend(
        [
            "=" * 60,
            "RFI SPECTRUM ANALYSIS REPORT",
            "=" * 60,
            "",
            "Project",
            "-------",
            "RFI Spectrum Analysis Toolkit",
            "",
            "Generated",
            "---------",
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "",
        ]
    )


def _write_dataset_summary(
    lines: list[str],
    statistics: StatisticsResult,
) -> None:
    """
    Write dataset summary.
    """

    lines.extend(
        [
            "=" * 60,
            "DATASET SUMMARY",
            "=" * 60,
            "",
            f"Observations        : {statistics.observation_count}",
            f"Frequency Bins      : {statistics.frequency_bins}",
            "",
            (
                "Frequency Range     : "
                f"{FREQUENCY_START:.2f} MHz"
                f" - "
                f"{FREQUENCY_STOP:.2f} MHz"
            ),
            (
                "Observation Band    : "
                f"{BAND_START:.2f} MHz"
                f" - "
                f"{BAND_STOP:.2f} MHz"
            ),
            "",
        ]
    )


def _write_spectrum_statistics(
    lines: list[str],
    statistics: StatisticsResult,
) -> None:
    """
    Write spectrum statistics.
    """

    lines.extend(
        [
            "=" * 60,
            "SPECTRUM STATISTICS",
            "=" * 60,
            "",
            (
                "Minimum Power       : "
                f"{statistics.minimum_power:.3f}"
            ),
            (
                "Maximum Power       : "
                f"{statistics.maximum_power:.3f}"
            ),
            (
                "Mean Power          : "
                f"{statistics.mean_power:.3f}"
            ),
            (
                "Median Power        : "
                f"{statistics.median_power:.3f}"
            ),
            (
                "Standard Deviation  : "
                f"{statistics.standard_deviation:.3f}"
            ),
            (
                "Dynamic Range       : "
                f"{statistics.dynamic_range:.3f}"
            ),
            "",
        ]
    )


def _write_peak_summary(
    lines: list[str],
    peak_results: PeakDetectionResult,
    statistics: StatisticsResult,
) -> None:
    """
    Write peak detection summary.
    """

    lines.extend(
        [
            "=" * 60,
            "PEAK DETECTION",
            "=" * 60,
            "",
            (
                "Detection Threshold : "
                f"{peak_results.threshold:.3f}"
            ),
            "",
            (
                "Total Peaks         : "
                f"{statistics.total_peaks}"
            ),
            (
                "In-band Peaks       : "
                f"{statistics.in_band_peaks}"
            ),
            (
                "Out-band Peaks      : "
                f"{statistics.out_band_peaks}"
            ),
            (
                "Peak Density        : "
                f"{statistics.peak_density:.4f}"
            ),
            (
                "In-band Percentage  : "
                f"{statistics.in_band_percentage:.2f}%"
            ),
            (
                "Out-band Percentage : "
                f"{statistics.out_band_percentage:.2f}%"
            ),
            "",
        ]
    )

def _write_top_peak_table(
    lines: list[str],
    peak_results: PeakDetectionResult,
) -> None:
    """
    Write the strongest detected RFI peaks.

    Parameters
    ----------
    lines : list[str]
        Report content.

    peak_results : PeakDetectionResult
        Peak detection results.
    """

    lines.extend(
        [
            "=" * 60,
            "TOP RFI PEAKS",
            "=" * 60,
            "",
            (
                f"{'Rank':<6}"
                f"{'Frequency':<15}"
                f"{'Power':<15}"
                f"{'Prominence':<15}"
                f"{'Source'}"
            ),
            "-" * 80,
        ]
    )

    if not peak_results.top_peaks:

        lines.append("No peaks detected.")

    else:

        for rank, peak in enumerate(
            peak_results.top_peaks,
            start=1,
        ):

            source = (
                peak.estimated_source
                if peak.estimated_source
                else "Unknown"
            )

            lines.append(
                f"{rank:<6}"
                f"{peak.frequency:<15.2f}"
                f"{peak.power:<15.3f}"
                f"{peak.prominence:<15.3f}"
                f"{source}"
            )

    lines.append("")


def _write_generated_files(
    lines: list[str],
    output_files: OutputFiles,
) -> None:
    """
    Write generated output files.

    Parameters
    ----------
    lines : list[str]
        Report content.

    output_files : OutputFiles
        Generated figure paths.
    """

    lines.extend(
        [
            "=" * 60,
            "GENERATED FILES",
            "=" * 60,
            "",
            f"✓ {output_files.spectrum_plot.name}",
            f"✓ {output_files.comparison_plot.name}",
            f"✓ {output_files.heatmap_plot.name}",
            f"✓ {output_files.histogram_plot.name}",
            f"✓ {output_files.top_peaks_plot.name}",
            "",
            "=" * 60,
            "END OF REPORT",
            "=" * 60,
        ]
    )


def generate_report(
    data: PreprocessedData,
    peak_results: PeakDetectionResult,
    statistics: StatisticsResult,
    output_files: OutputFiles,
) -> Path:
    """
    Generate the complete analysis report.

    Parameters
    ----------
    data : PreprocessedData
        Preprocessed spectrum.

    peak_results : PeakDetectionResult
        Peak detection results.

    statistics : StatisticsResult
        Statistical summary.

    output_files : OutputFiles
        Generated visualization files.

    Returns
    -------
    Path
        Path to the generated report.
    """

    # Reserved for future dataset-specific reporting.
    _ = data

    lines: list[str] = []

    _write_project_information(
        lines
    )

    _write_dataset_summary(
        lines,
        statistics,
    )

    _write_spectrum_statistics(
        lines,
        statistics,
    )

    _write_peak_summary(
        lines,
        peak_results,
        statistics,
    )

    _write_top_peak_table(
        lines,
        peak_results,
    )

    _write_generated_files(
        lines,
        output_files,
    )

    output_directory = Path(
        OUTPUT_DIRECTORY
    )

    output_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    report_path = (
        output_directory
        / REPORT_FILENAME
    )

    report_path.write_text(
        "\n".join(lines),
        encoding="utf-8",
    )

    return report_path