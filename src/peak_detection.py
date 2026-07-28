"""
peak_detection.py

Peak detection utilities for the RFI Spectrum Analysis Toolkit.

This module identifies Radio Frequency Interference (RFI) peaks from the
preprocessed mean spectrum using SciPy's peak detection algorithm. Each
detected peak is represented by an immutable Peak object containing its
frequency, power, prominence, observation-band status, and estimated
signal source.

Responsibilities
----------------
- Calculate adaptive peak detection threshold.
- Detect significant peaks.
- Compute peak prominences.
- Estimate likely RFI source.
- Construct Peak objects.
- Rank peaks by signal strength.
- Count in-band and out-of-band peaks.
- Return a PeakDetectionResult object.

Author: <Your Name>
Project: RFI Spectrum Analysis Toolkit
"""

from __future__ import annotations

from typing import List

import numpy as np
from scipy.signal import find_peaks
from scipy.signal import peak_prominences

from src.config import (
    KNOWN_RFI_SOURCES,
    PEAK_DISTANCE,
    PEAK_PROMINENCE,
    RFI_THRESHOLD_DB,
    TOP_N_PEAKS,
)

from src.models import (
    Peak,
    PeakDetectionResult,
    PreprocessedData,
)


def _calculate_threshold(
    data: PreprocessedData,
) -> float:
    """
    Calculate the adaptive peak detection threshold.

    Parameters
    ----------
    data : PreprocessedData
        Preprocessed spectrum.

    Returns
    -------
    float
        Threshold above which peaks are considered RFI.
    """

    return (
        data.noise_floor
        + RFI_THRESHOLD_DB
        * np.std(data.mean_spectrum)
    )


def _estimate_rfi_source(
    frequency: float,
) -> str | None:
    """
    Estimate the likely source of an RFI peak.

    Parameters
    ----------
    frequency : float
        Peak frequency in MHz.

    Returns
    -------
    str | None
        Estimated source or None.
    """

    for source in KNOWN_RFI_SOURCES:

        if (
            source["start"]
            <= frequency
            <= source["end"]
        ):
            return source["name"]

    return None


def _detect_peaks(
    data: PreprocessedData,
    threshold: float,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Detect spectrum peaks.

    Parameters
    ----------
    data : PreprocessedData
        Preprocessed spectrum.

    threshold : float
        Detection threshold.

    Returns
    -------
    tuple
        Peak indices and prominences.
    """

    peak_indices, _ = find_peaks(
        data.mean_spectrum,
        height=threshold,
        prominence=PEAK_PROMINENCE,
        distance=PEAK_DISTANCE,
    )

    prominences = peak_prominences(
        data.mean_spectrum,
        peak_indices,
    )[0]

    return (
        peak_indices,
        prominences,
    )


def _build_peak_objects(
    data: PreprocessedData,
    peak_indices: np.ndarray,
    prominences: np.ndarray,
) -> List[Peak]:
    """
    Convert detected peaks into Peak objects.

    Parameters
    ----------
    data : PreprocessedData

    peak_indices : ndarray

    prominences : ndarray

    Returns
    -------
    list[Peak]
    """

    peaks: List[Peak] = []

    for index, prominence in zip(
        peak_indices,
        prominences,
    ):

        frequency = float(
            data.frequency_axis[index]
        )

        power = float(
            data.mean_spectrum[index]
        )

        in_band = bool(
            data.in_band_mask[index]
        )

        source = _estimate_rfi_source(
            frequency
        )

        peaks.append(
            Peak(
                index=int(index),
                frequency=frequency,
                power=power,
                prominence=float(prominence),
                in_band=in_band,
                estimated_source=source,
            )
        )

    return peaks

def _rank_peaks(
    peaks: List[Peak],
) -> List[Peak]:
    """
    Rank detected peaks by descending power.

    Parameters
    ----------
    peaks : list[Peak]
        Detected peaks.

    Returns
    -------
    list[Peak]
        Top-ranked peaks.
    """

    ranked_peaks = sorted(
        peaks,
        key=lambda peak: peak.power,
        reverse=True,
    )

    return ranked_peaks[:TOP_N_PEAKS]


def _count_band_peaks(
    peaks: List[Peak],
) -> tuple[int, int]:
    """
    Count peaks inside and outside the observation band.

    Parameters
    ----------
    peaks : list[Peak]
        Detected peaks.

    Returns
    -------
    tuple[int, int]
        (in_band_count, out_band_count)
    """

    in_band_count = sum(
        peak.in_band for peak in peaks
    )

    out_band_count = (
        len(peaks) - in_band_count
    )

    return (
        in_band_count,
        out_band_count,
    )


def run_peak_detection(
    data: PreprocessedData,
) -> PeakDetectionResult:
    """
    Execute the complete peak detection pipeline.

    Parameters
    ----------
    data : PreprocessedData
        Preprocessed spectrum.

    Returns
    -------
    PeakDetectionResult
        Results of peak detection.
    """

    threshold = _calculate_threshold(
        data
    )

    peak_indices, prominences = _detect_peaks(
        data,
        threshold,
    )

    peaks = _build_peak_objects(
        data,
        peak_indices,
        prominences,
    )

    top_peaks = _rank_peaks(
        peaks
    )

    (
        in_band_count,
        out_band_count,
    ) = _count_band_peaks(
        peaks
    )

    return PeakDetectionResult(
        threshold=threshold,
        peaks=peaks,
        top_peaks=top_peaks,
        in_band_count=in_band_count,
        out_band_count=out_band_count,
    )