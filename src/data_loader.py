"""
data_loader.py

Utilities for loading and validating radio spectrum datasets.

Responsibilities
----------------
- Load CSV files.
- Validate dataset structure.
- Generate the observation frequency axis.
- Provide basic dataset information.

Author: <Your Name>
Project: RFI Spectrum Analysis Toolkit
"""

from pathlib import Path

import numpy as np
import pandas as pd

from src.config import (
    FREQUENCY_START,
    FREQUENCY_STOP,
)


def load_data(csv_path: Path) -> pd.DataFrame:
    """
    Load a spectrum dataset from a CSV file.

    Parameters
    ----------
    csv_path : Path
        Path to the input CSV file.

    Returns
    -------
    pandas.DataFrame
        Loaded spectrum dataset.

    Raises
    ------
    FileNotFoundError
        If the file does not exist.

    ValueError
        If the CSV file is empty.

    RuntimeError
        If the CSV cannot be read.
    """

    if not csv_path.exists():
        raise FileNotFoundError(
            f"Dataset not found:\n{csv_path}"
        )

    try:
        dataframe = pd.read_csv(csv_path)

    except Exception as error:
        raise RuntimeError(
            f"Unable to read CSV file.\n{error}"
        ) from error

    if dataframe.empty:
        raise ValueError(
            "The supplied dataset is empty."
        )

    return dataframe


def create_frequency_axis(number_of_bins: int) -> np.ndarray:
    """
    Create the observation frequency axis.

    Parameters
    ----------
    number_of_bins : int
        Number of frequency bins.

    Returns
    -------
    numpy.ndarray
        Frequency axis in MHz.
    """

    return np.linspace(
        FREQUENCY_START,
        FREQUENCY_STOP,
        number_of_bins,
    )


def validate_dataset(dataframe: pd.DataFrame) -> None:
    """
    Validate the loaded dataset.

    Parameters
    ----------
    dataframe : pandas.DataFrame
        Input dataset.

    Raises
    ------
    ValueError
        If the dataset has invalid dimensions.
    """

    if dataframe.shape[0] < 1:
        raise ValueError(
            "Dataset contains no observations."
        )

    if dataframe.shape[1] < 2:
        raise ValueError(
            "Dataset contains insufficient frequency channels."
        )


def get_dataset_summary(
    dataframe: pd.DataFrame,
) -> dict:
    """
    Compute basic information about the dataset.

    Parameters
    ----------
    dataframe : pandas.DataFrame

    Returns
    -------
    dict
        Summary information.
    """

    memory_usage = (
        dataframe.memory_usage(deep=True).sum()
        / (1024 ** 2)
    )

    return {
        "observations": dataframe.shape[0],
        "frequency_bins": dataframe.shape[1],
        "missing_values": int(dataframe.isna().sum().sum()),
        "memory_usage_mb": round(memory_usage, 2),
    }