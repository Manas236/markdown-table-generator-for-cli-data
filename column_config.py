import enum
from dataclasses import dataclass
from typing import Any, Optional

class Alignment(enum.Enum):
    """
    Represents the horizontal alignment of text within a table column.
    """
    LEFT = "<"
    RIGHT = ">"
    CENTER = "^"
    DEFAULT = LEFT  # Default alignment if none specified

    def __str__(self) -> str:
        return self.value

    @classmethod
    def from_string(cls, s: str) -> "Alignment":
        """
        Converts a string representation to an Alignment enum member.
        Accepts 'left', 'right', 'center' (case-insensitive) or their symbols '<', '>', '^'.
        """
        s_lower = s.lower()
        if s_lower in ("left", "<"):
            return cls.LEFT
        elif s_lower in ("right", ">"):
            return cls.RIGHT
        elif s_lower in ("center", "^"):
            return cls.CENTER
        else:
            raise ValueError(f"Invalid alignment string: '{s}'. Expected 'left', 'right', 'center' or '<', '>', '^'.")

@dataclass(frozen=True)
class ColumnConfig:
    """
    Configuration for a single column in a Markdown table.

    Attributes:
        header: The text to be displayed in the table header for this column.
        data_key: The key used to extract the corresponding data from a row
                  (e.g., a dictionary key for a list of dictionaries, or a CSV header).
        alignment: The alignment for the column's content (LEFT, RIGHT, CENTER).
                   Defaults to LEFT.
    """
    header: str
    data_key: str
    alignment: Alignment = Alignment.DEFAULT

    def __post_init__(self):
        """
        Performs basic validation after initialization.
        """
        if not self.header:
            raise ValueError("Column header cannot be empty.")
        if not self.data_key:
            raise ValueError("Column data key cannot be empty.")

    @classmethod
    def from_string(cls, config_string: str) -> "ColumnConfig":
        """
        Parses a column configuration string into a ColumnConfig object.

        Expected format: "Header:data_key:alignment"
        Optional parts:
            - If only "Header:data_key" is provided, alignment defaults to LEFT.
            - If only "Key" is provided, Header defaults to "Key", data_key to "Key",
              and alignment defaults to LEFT.

        Examples:
            "Name:full_name:left" -> ColumnConfig(header="Name", data_key="full_name", alignment=Alignment.LEFT)
            "Age:age"             -> ColumnConfig(header="Age", data_key="age", alignment=Alignment.LEFT)
            "ID"                  -> ColumnConfig(header="ID", data_key="ID", alignment=Alignment.LEFT)

        Args:
            config_string: The string representation of the column configuration.

        Returns:
            A ColumnConfig instance.

        Raises:
            ValueError: If the string format is invalid or alignment is unrecognized.
        """
        parts = config_string.split(':')
        num_parts = len(parts)

        if num_parts == 1:
            header = parts[0]
            data_key = parts[0]
            alignment = Alignment.DEFAULT
        elif num_parts == 2:
            header = parts[0]
            data_key = parts[1]
            alignment = Alignment.DEFAULT
        elif num_parts == 3:
            header = parts[0]
            data_key = parts[1]
            try:
                alignment = Alignment.from_string(parts[2])
            except ValueError as e:
                raise ValueError(f"Invalid alignment specified in '{config_string}': {e}") from e
        else:
            raise ValueError(f"Invalid column configuration string format: '{config_string}'. "
                             "Expected 'Header:data_key:alignment', 'Header:data_key', or 'Key'.")

        return cls(header=header, data_key=data_key, alignment=alignment)

    def get_cell_value(self, row_data: dict[str, Any]) -> str:
        """
        Extracts and formats the cell value from a dictionary representing a row
        of data, using the column's `data_key`.

        Args:
            row_data: A dictionary containing the data for a single row.

        Returns:
            The string representation of the cell's value. Returns an empty string
            if the `data_key` is not found in `row_data` or the value is None.
        """
        value = row_data.get(self.data_key)
        return str(value) if value is not None else ""