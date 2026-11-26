from pathlib import Path
from itertools import chain
import pandas as pd



def discover_excel_files(directory: Path) -> list[Path]:
    """
    Discover all Excel files in the specified directory.

    Args:
        directory: Directory containing monthly sales files.

    Returns:
        A sorted list of Excel file paths.

    Raises:
        FileNotFoundError: If the directory does not exist.
        NotADirectoryError: If the provided path is not a directory.
    """

    if not directory.exists():
        raise FileNotFoundError(
            f"Sales directory not found: {directory}"
        )

    if not directory.is_dir():
        raise NotADirectoryError(
            f"Provided path is not a directory: {directory}"
        )

    excel_files = sorted(chain(directory.glob("*.xlsx"), directory.glob("*xls")))


    return excel_files








def read_excel_files(files: list[Path]) -> pd.DataFrame:
    """
    Read multiple Excel files and combine their records.

    Args:
        files: List of Excel file paths.

    Returns:
        A combined Pandas DataFrame.

    Raises:
        RuntimeError: If an Excel file cannot be read.
    """

    dataframes = []

    for file_path in files:

        try:
            df = pd.read_excel(file_path)

            # Track the original source file.
            df["Source File"] = file_path.name

            dataframes.append(df)

        except Exception as error:
            raise RuntimeError(
                f"Failed to read Excel file: {file_path.name}. "
                f"Reason: {error}"
            ) from error

    if not dataframes:
        return pd.DataFrame()

    combined_df = pd.concat(
        dataframes,
        ignore_index=True
    )

    return combined_df
