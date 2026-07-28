"""
preprocessing.py

Data preprocessing utilities for the RFI Spectrum Analysis Toolkit.

This module transforms the raw spectrum dataset into a
PreprocessedData object that is consumed by downstream analysis
modules such as peak detection, statistics, visualization, and
report generation.

Responsibilities
----------------
- Convert the dataset to a NumPy array.
- Handle missing values.
- Generate the observation frequency axis.
- Compute mean and max-hold spectra.
- Estimate the receiver noise floor.
- Create observation band masks.

Author: <Your Name>
Project: RFI Spectrum Analysis Toolkit
"""

import numpy as np
import pandas as pd

from src.config import (
    BAND_START,
    BAND_STOP,
    FREQUENCY_START,
    FREQUENCY_STOP,
    HANDLE_MISSING_VALUES,
    NOISE_FLOOR_PERCENTILE,
)

from src.models import PreprocessedData


def _dataframe_to_numpy(dataframe: pd.DataFrame) -> np.ndarray:
    """
    Convert the input DataFrame to a NumPy array.
    """

    return dataframe.iloc[:, 1:].to_numpy(dtype=float)


def _handle_missing_values(spectrum: np.ndarray) -> np.ndarray:
    """
    Replace missing values with the corresponding
    column mean.
    """

    if not HANDLE_MISSING_VALUES:
        return spectrum

    if not np.isnan(spectrum).any():
        return spectrum

    spectrum = spectrum.copy()

    column_means = np.nanmean(spectrum, axis=0)

    missing_indices = np.where(np.isnan(spectrum))

    spectrum[missing_indices] = np.take(
        column_means,
        missing_indices[1],
    )

    return spectrum


def _create_frequency_axis(number_of_bins: int) -> np.ndarray:
    """
    Generate the observation frequency axis.
    """

    return np.linspace(
        FREQUENCY_START,
        FREQUENCY_STOP,
        number_of_bins,
    )


def _compute_mean_spectrum(
    spectrum: np.ndarray,
) -> np.ndarray:
    """
    Compute the mean spectrum.
    """

    return np.mean(spectrum, axis=0)


def _compute_max_hold_spectrum(
    spectrum: np.ndarray,
) -> np.ndarray:
    """
    Compute the max-hold spectrum.
    """

    return np.max(spectrum, axis=0)


def _estimate_noise_floor(
    mean_spectrum: np.ndarray,
) -> float:
    """
    Estimate the receiver noise floor.
    """

    return float(
        np.percentile(
            mean_spectrum,
            NOISE_FLOOR_PERCENTILE,
        )
    )


def _compute_median_level(
    mean_spectrum: np.ndarray,
) -> float:
    """
    Compute the median spectrum level.
    """

    return float(
        np.median(mean_spectrum)
    )


def _create_band_masks(
    frequency_axis: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Create boolean masks for the desired
    observation band.
    """

    in_band_mask = (
        (frequency_axis >= BAND_START)
        & (frequency_axis <= BAND_STOP)
    )

    out_band_mask = ~in_band_mask

    return (
        in_band_mask,
        out_band_mask,
    )


def preprocess_data(
    dataframe: pd.DataFrame,
) -> PreprocessedData:
    """
    Execute the complete preprocessing pipeline.

    Parameters
    ----------
    dataframe : pandas.DataFrame
        Raw spectrum dataset.

    Returns
    -------
    PreprocessedData
        Preprocessed spectrum ready for analysis.
    """

    if dataframe.empty:
        raise ValueError(
            "Input dataset is empty."
        )

    spectrum = _dataframe_to_numpy(dataframe)

    spectrum = _handle_missing_values(
        spectrum
    )

    frequency_axis = _create_frequency_axis(
        spectrum.shape[1]
    )

    mean_spectrum = _compute_mean_spectrum(
        spectrum
    )

    max_hold_spectrum = _compute_max_hold_spectrum(
        spectrum
    )

    noise_floor = _estimate_noise_floor(
        mean_spectrum
    )

    median_level = _compute_median_level(
        mean_spectrum
    )

    (
        in_band_mask,
        out_band_mask,
    ) = _create_band_masks(
        frequency_axis
    )

    return PreprocessedData(
        raw_dataframe=dataframe,
        spectrum=spectrum,
        frequency_axis=frequency_axis,
        mean_spectrum=mean_spectrum,
        max_hold_spectrum=max_hold_spectrum,
        noise_floor=noise_floor,
        median_level=median_level,
        in_band_mask=in_band_mask,
        out_band_mask=out_band_mask,
    )