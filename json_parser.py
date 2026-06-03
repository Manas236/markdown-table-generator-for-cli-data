import json
import os
from typing import Union, List, Dict, Any, TextIO

class JsonParsingError(Exception):
    """Custom exception for JSON parsing failures in the Markdown Table Generator."""
    pass

def parse_json_data(
    source: Union[str, TextIO],
    is_file_path: bool = False
) -> List[Dict[str, Any]]:
    """
    Parses JSON data from a string, a file-like object, or a file path.

    This function is designed to convert JSON input into a consistent
    list of dictionaries, suitable for conversion into a Markdown table.
    It supports parsing JSON strings, data from open file-like objects
    (like `sys.stdin`), or directly from a file specified by its path.

    Args:
        source: The source of the JSON data.
                - If `is_file_path` is True, `source` must be a string
                  representing the file path.
                - If `is_file_path` is False, `source` can be a JSON string
                  or an open file-like object (e.g., `sys.stdin`).
        is_file_path: A boolean flag. If True, `source` is interpreted as
                      a file path. If False, `source` is interpreted as
                      either a JSON string or a file-like object.

    Returns:
        A list of dictionaries. Each dictionary represents a row in the
        data, with keys as column headers. If the top-level JSON structure
        is a single dictionary, it will be wrapped in a list to ensure a
        consistent output type. Returns an empty list if the parsed JSON
        resolves to `None` or an effectively empty collection.

    Raises:
        JsonParsingError: If the input data is not valid JSON, if the
                          specified file path does not exist or cannot be
                          read, or if the parsed JSON structure is not
                          suitable for tabular conversion (i.e., not a list
                          of dictionaries or a single dictionary).
        TypeError: If `source` is not of an expected type based on
                   `is_file_path`.
    """
    raw_data: Any

    if is_file_path:
        if not isinstance(source, str):
            raise TypeError(
                "When 'is_file_path' is True, 'source' must be a string "
                "representing the file path."
            )
        if not os.path.exists(source):
            raise JsonParsingError(f"File not found: '{source}'")
        if not os.path.isfile(source):
            raise JsonParsingError(f"Path is not a file: '{source}'")

        try:
            with open(source, 'r', encoding='utf-8') as f:
                raw_data = json.load(f)
        except json.JSONDecodeError as e:
            raise JsonParsingError(f"Invalid JSON format in file '{source}': {e}") from e
        except IOError as e:
            raise JsonParsingError(f"Error reading file '{source}': {e}") from e
    else:
        if isinstance(source, str):
            try:
                raw_data = json.loads(source)
            except json.JSONDecodeError as e:
                raise JsonParsingError(f"Invalid JSON string format: {e}") from e
        elif hasattr(source, 'read'):  # Check if it's a file-like object
            try:
                raw_data = json.load(source)
            except json.JSONDecodeError as e:
                # For stdin or generic TextIO, we can't reliably get a filename
                raise JsonParsingError(f"Invalid JSON format from input stream: {e}") from e
            except IOError as e:
                raise JsonParsingError(f"Error reading from input stream: {e}") from e
        else:
            raise TypeError(
                "Unsupported source type. When 'is_file_path' is False, 'source' "
                "must be a JSON string or a file-like object."
            )

    # Normalize parsed data to a list of dictionaries
    if raw_data is None:
        return []
    elif isinstance(raw_data, dict):
        # If the top-level is a single dictionary, wrap it in a list to represent a single row
        return [raw_data]
    elif isinstance(raw_data, list):
        if not all(isinstance(item, dict) for item in raw_data):
            raise JsonParsingError(
                "JSON list must contain only dictionaries. "
                "Received a list with non-dictionary items, unsuitable for tabular data."
            )
        return raw_data
    else:
        # Scalar values or other complex types (e.g., list of lists of scalars)
        # are not directly convertible to a table of rows (dicts).
        raise JsonParsingError(
            f"Unsupported top-level JSON structure. Expected a list of dictionaries "
            f"or a single dictionary. Got: '{type(raw_data).__name__}'."
        )