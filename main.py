"""
main.py

Entry point for the RFI Spectrum Analysis Toolkit.

This script orchestrates the complete analysis workflow:

1. Load the input CSV dataset.
2. Preprocess the radio spectrum data.
3. Detect Radio Frequency Interference (RFI) peaks.
4. Compute statistical summaries.
5. Generate visualizations.
6. Produce the analysis report.

Usage
-----
python main.py path/to/observation.csv

Example
-------
python main.py sample_data/sample.csv

Author: <Your Name>
Project: RFI Spectrum Analysis Toolkit
"""

from pathlib import Path
import argparse
import sys

from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.peak_detection import run_peak_detection
from src.statistics import compute_statistics
from src.visualization import generate_all_figures
from src.reporting import generate_report


def parse_arguments() -> Path:
    """
    Parse command-line arguments.

    Returns
    -------
    Path
        Path to the input CSV file.
    """

    parser = argparse.ArgumentParser(
        description="RFI Spectrum Analysis Toolkit"
    )

    parser.add_argument(
        "csv_file",
        type=Path,
        help="Path to the CSV spectrum dataset."
    )

    args = parser.parse_args()

    return args.csv_file


def validate_input(csv_path: Path) -> None:
    """
    Validate the supplied CSV file.

    Parameters
    ----------
    csv_path : Path
        Path to the dataset.

    Raises
    ------
    FileNotFoundError
        If the file does not exist.

    ValueError
        If the supplied file is not a CSV.
    """

    if not csv_path.exists():
        raise FileNotFoundError(
            f"Input file not found:\n{csv_path}"
        )

    if csv_path.suffix.lower() != ".csv":
        raise ValueError(
            "Input file must be a CSV."
        )


def main() -> None:
    """
    Execute the complete RFI analysis workflow.
    """

    try:
        print("\n========== RFI Spectrum Analysis Toolkit ==========\n")

        csv_path = parse_arguments()

        validate_input(csv_path)

        print("[1/6] Loading dataset...")
        dataframe = load_data(csv_path)

        print("[2/6] Preprocessing data...")
        processed_data = preprocess_data(dataframe)

        print("[3/6] Detecting RFI peaks...")
        peak_results = run_peak_detection(processed_data)

        print("[4/6] Computing statistics...")
        statistics = compute_statistics(
            processed_data,
            peak_results,
        )

        print("[5/6] Generating visualizations...")
        output_files = generate_all_figures(
            processed_data,
            peak_results,
            statistics,
        )

        print("[6/6] Generating report...")
        report_path =generate_report(
            processed_data,
            peak_results,
            statistics,
            output_files,
        )

        print("\nAnalysis completed successfully.")

    except Exception as error:
        print(f"\nERROR: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()