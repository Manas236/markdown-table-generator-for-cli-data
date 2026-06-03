import csv
from typing import List, Dict, IO, Any

def parse_csv_stream(stream: IO[str]) -> List[Dict[str, str]]:
    """
    Parses a CSV stream (e.g., from an open file object like sys.stdin or a file)
    into a list of dictionaries.

    Each dictionary represents a row, with keys being the column headers.
    Leading/trailing whitespace is stripped from both headers and cell values.

    Args:
        stream: A file-like object opened in text mode, providing CSV data.

    Returns:
        A list of dictionaries, where each dictionary is a row of the CSV data.

    Raises:
        ValueError: If there is an error parsing the CSV content or an unexpected
                    issue occurs during parsing.
    """
    data: List[Dict[str, str]] = []
    try:
        # Use DictReader to automatically map rows to dictionaries using header row as keys
        reader = csv.DictReader(stream)

        # Process each row
        for row in reader:
            cleaned_row: Dict[str, str] = {}
            for k, v in row.items():
                # Strip whitespace from keys (column headers) and values
                # If a value is None (which is rare for DictReader, usually it's ""),
                # treat it as an empty string after stripping.
                cleaned_key = k.strip() if k is not None else ""
                cleaned_value = v.strip() if v is not None else ""
                cleaned_row[cleaned_key] = cleaned_value
            data.append(cleaned_row)
        return data
    except csv.Error as e:
        # Catch specific CSV parsing errors
        raise ValueError(f"Error parsing CSV stream: {e}") from e
    except Exception as e:
        # Catch any other unexpected errors during stream processing
        raise ValueError(f"An unexpected error occurred while parsing CSV stream: {e}") from e

def parse_csv_file(file_path: str) -> List[Dict[str, str]]:
    """
    Parses a CSV file from the given file path into a list of dictionaries.

    Each dictionary represents a row, with keys being the column headers.
    Leading/trailing whitespace is stripped from both headers and cell values.

    Args:
        file_path: The path to the CSV file.

    Returns:
        A list of dictionaries, where each dictionary is a row of the CSV data.

    Raises:
        FileNotFoundError: If the file specified by `file_path` does not exist.
        ValueError: If there is an error parsing the CSV content or an unexpected
                    issue occurs during file reading or parsing.
    """
    try:
        # Open the file with utf-8 encoding, use newline='' for universal newline handling
        with open(file_path, mode='r', newline='', encoding='utf-8') as csv_file:
            return parse_csv_stream(csv_file)
    except FileNotFoundError:
        # Re-raise FileNotFoundError as it's a specific and expected error
        raise
    except ValueError as e:
        # Re-raise ValueError from parse_csv_stream, but add context
        raise ValueError(f"Error parsing CSV file '{file_path}': {e}") from e
    except Exception as e:
        # Catch any other unexpected errors during file opening or initial reading
        raise ValueError(f"An unexpected error occurred while reading or parsing '{file_path}': {e}") from e