"""
utils.py

General utility functions for the RFI Spectrum Analysis Toolkit.

This module contains reusable helper functions that are independent
of spectrum analysis, visualization, and reporting.

Author: <Your Name>
Project: RFI Spectrum Analysis Toolkit
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path


def ensure_directory(
    directory: str | Path,
) -> Path:
    """
    Create a directory if it does not exist.

    Parameters
    ----------
    directory : str | Path
        Directory path.

    Returns
    -------
    Path
        Directory path.
    """

    directory = Path(directory)

    directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    return directory


def current_timestamp() -> str:
    """
    Return the current timestamp.

    Returns
    -------
    str
        Timestamp formatted for reports.
    """

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


def format_frequency(
    frequency: float,
) -> str:
    """
    Format a frequency value.

    Parameters
    ----------
    frequency : float
        Frequency in MHz.

    Returns
    -------
    str
        Formatted frequency string.
    """

    return f"{frequency:.2f} MHz"


def format_power(
    power: float,
) -> str:
    """
    Format a power value.

    Parameters
    ----------
    power : float

    Returns
    -------
    str
        Formatted power string.
    """

    return f"{power:.3f}"


def separator(
    length: int = 60,
    character: str = "=",
) -> str:
    """
    Generate a separator line.

    Parameters
    ----------
    length : int
        Line length.

    character : str
        Separator character.

    Returns
    -------
    str
        Separator string.
    """

    return character * length