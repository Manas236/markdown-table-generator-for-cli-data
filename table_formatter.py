import csv
from io import StringIO

def format_markdown_table(data, columns=None, alignment=None):
    """
    Generates a Markdown table string from a list of dictionaries.

    Args:
        data (list): A list of dictionaries, where each dictionary represents a row.
        columns (list, optional): A list of column names (keys from dictionaries)
                                  to include in the table. If None, all keys from
                                  the first row are used.
        alignment (dict, optional): A dictionary mapping column names to alignment
                                    strings ('left', 'center', 'right').
                                    Defaults to 'left' for all columns.

    Returns:
        str: A string representing the Markdown table.
    """
    if not data:
        return ""

    if columns is None:
        columns = list(data[0].keys())

    # Ensure all specified columns exist, add missing ones with empty strings
    for col in columns:
        for row in data:
            row.setdefault(col, "")

    # Prepare header
    header = [col.strip() for col in columns]

    # Prepare rows
    rows = []
    for row_dict in data:
        rows.append([str(row_dict.get(col, "")).strip() for col in columns])

    # Calculate column widths
    col_widths = [len(h) for h in header]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(cell))

    # Build separator line
    separator_parts = []
    for i, width in enumerate(col_widths):
        align_char = ":"
        col_name = columns[i]
        col_align = alignment.get(col_name, 'left') if alignment else 'left'

        if col_align == 'left':
            separator_parts.append(":" + "-" * width)
        elif col_align == 'center':
            separator_parts.append(":" + "-" * (width - 1) + ":")
        elif col_align == 'right':
            separator_parts.append("-" * width + ":")
        else:  # Default to left
            separator_parts.append(":" + "-" * width)

    separator = "| " + " | ".join(separator_parts) + " |"

    # Build header line
    header_line_parts = []
    for i, h in enumerate(header):
        header_line_parts.append(h.ljust(col_widths[i]))
    header_line = "| " + " | ".join(header_line_parts) + " |"

    # Build data lines
    data_lines = []
    for row in rows:
        data_line_parts = []
        for i, cell in enumerate(row):
            col_name = columns[i]
            col_align = alignment.get(col_name, 'left') if alignment else 'left'
            width = col_widths[i]

            if col_align == 'left':
                data_line_parts.append(cell.ljust(width))
            elif col_align == 'center':
                data_line_parts.append(cell.center(width))
            elif col_align == 'right':
                data_line_parts.append(cell.rjust(width))
            else: # Default to left
                data_line_parts.append(cell.ljust(width))
        data_lines.append("| " + " | ".join(data_line_parts) + " |")

    # Combine all parts
    return "\n".join([header_line, separator] + data_lines)

def read_csv_from_string(csv_string):
    """
    Reads CSV data from a string and returns it as a list of dictionaries.

    Args:
        csv_string (str): A string containing CSV formatted data.

    Returns:
        list: A list of dictionaries representing the CSV data.
    """
    if not csv_string:
        return []
    f = StringIO(csv_string)
    reader = csv.DictReader(f)
    return list(reader)

def read_csv_from_file(filepath):
    """
    Reads CSV data from a file and returns it as a list of dictionaries.

    Args:
        filepath (str): The path to the CSV file.

    Returns:
        list: A list of dictionaries representing the CSV data.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return []
    except Exception as e:
        print(f"Error reading CSV file {filepath}: {e}")
        return []

if __name__ == '__main__':
    # Example Usage

    # 1. From a list of dictionaries
    sample_data_dicts = [
        {"Name": "Alice", "Age": 30, "City": "New York"},
        {"Name": "Bob", "Age": 25, "City": "Los Angeles", "Occupation": "Engineer"},
        {"Name": "Charlie", "Age": 35, "City": "Chicago"}
    ]

    print("--- Example 1: List of Dictionaries ---")
    table_output1 = format_markdown_table(sample_data_dicts)
    print(table_output1)
    print("\n")

    # 2. With specific columns and alignment
    print("--- Example 2: Specific Columns and Alignment ---")
    columns_to_include = ["Name", "City", "Age"]
    column_alignment = {"Name": "left", "City": "center", "Age": "right"}
    table_output2 = format_markdown_table(sample_data_dicts, columns=columns_to_include, alignment=column_alignment)
    print(table_output2)
    print("\n")

    # 3. From a CSV string
    sample_csv_string = """Name,Age,City
David,28,Houston
Eve,32,Phoenix
Frank,40,Philadelphia"""

    print("--- Example 3: CSV String ---")
    data_from_string = read_csv_from_string(sample_csv_string)
    table_output3 = format_markdown_table(data_from_string, columns=["Name", "City"], alignment={"City": "center"})
    print(table_output3)
    print("\n")

    # 4. From a CSV file (create a dummy file for demonstration)
    dummy_csv_content = """ID,Product,Price,InStock
1,Laptop,1200.50,True
2,Mouse,25.99,False
3,Keyboard,75.00,True"""
    dummy_csv_filename = "sample_data.csv"
    try:
        with open(dummy_csv_filename, "w", encoding="utf-8") as f:
            f.write(dummy_csv_content)

        print(f"--- Example 4: CSV File ('{dummy_csv_filename}') ---")
        data_from_file = read_csv_from_file(dummy_csv_filename)
        if data_from_file:
            table_output4 = format_markdown_table(data_from_file, columns=["Product", "Price"], alignment={"Price": "right"})
            print(table_output4)
        print("\n")
    finally:
        # Clean up dummy file
        import os
        if os.path.exists(dummy_csv_filename):
            os.remove(dummy_csv_filename)
            print(f"Cleaned up dummy file: {dummy_csv_filename}")