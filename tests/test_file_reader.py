from pathlib import Path

import pytest

from services.file_reader import discover_excel_files, read_excel_files

import pandas as pd



def test_discover_excel_files(tmp_path):
    """Test discovery of Excel files."""

    (tmp_path / "january.xlsx").touch()
    (tmp_path / "february.xlsx").touch()
    (tmp_path / "notes.txt").touch()

    result = discover_excel_files(tmp_path)

    assert len(result) == 2
    assert all(file.suffix == ".xlsx" for file in result)


def test_empty_directory(tmp_path):
    """Test discovery when no Excel files exist."""

    result = discover_excel_files(tmp_path)

    assert result == []


def test_missing_directory(tmp_path):
    """Test handling of a nonexistent directory."""

    missing_directory = tmp_path / "missing"

    with pytest.raises(FileNotFoundError):
        discover_excel_files(missing_directory)


def test_path_is_file(tmp_path):
    """Test handling when the provided path is a file."""

    file_path = tmp_path / "sample.xlsx"
    file_path.touch()

    with pytest.raises(NotADirectoryError):
        discover_excel_files(file_path)







def test_read_multiple_excel_files(tmp_path):
    """Test reading and combining multiple Excel files."""

    january_data = pd.DataFrame({
        "Date": ["01-01-2026"],
        "Product": ["Laptop"],
        "Category": ["Electronics"],
        "Quantity": [2],
        "Unit Price": [45000]
    })

    february_data = pd.DataFrame({
        "Date": ["01-02-2026"],
        "Product": ["Mouse"],
        "Category": ["Accessories"],
        "Quantity": [5],
        "Unit Price": [500]
    })

    january_file = tmp_path / "january.xlsx"
    february_file = tmp_path / "february.xlsx"

    january_data.to_excel(
        january_file,
        index=False
    )

    february_data.to_excel(
        february_file,
        index=False
    )

    result = read_excel_files([
        january_file,
        february_file
    ])

    assert len(result) == 2

    assert "Laptop" in result["Product"].values
    assert "Mouse" in result["Product"].values

    assert "Source File" in result.columns


def test_read_empty_file_list():
    """Test reading when no Excel files are provided."""

    result = read_excel_files([])

    assert isinstance(result, pd.DataFrame)
    assert result.empty


def test_invalid_excel_file(tmp_path):
    """Test handling of an invalid Excel workbook."""

    invalid_file = tmp_path / "invalid.xlsx"
    invalid_file.write_text("This is not an Excel file")

    with pytest.raises(RuntimeError):
        read_excel_files([invalid_file])


