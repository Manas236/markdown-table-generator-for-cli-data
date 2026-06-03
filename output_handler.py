def display_markdown_table(markdown_table_string: str) -> None:
    """
    Displays the generated Markdown table to standard output.

    This function is responsible for presenting the final Markdown table
    to the user via the command-line interface. It prints the provided
    string directly, ensuring the output is ready for consumption in
    terminals, README files, or other text-based documentation.

    Args:
        markdown_table_string: The string representation of the Markdown table
                               to be displayed.
    """
    print(markdown_table_string)