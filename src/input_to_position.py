"""
Helper method to convert user input into a chess position.
"""

from chess_engine.ChessPosition import ChessPosition

def input_to_position(input_str: str) -> ChessPosition:
    """
    Convert user input (e.g., "e2") into a ChessPosition object.
    """
    if len(input_str) != 2:
        raise ValueError("Invalid input length. Input should be in the format 'e2'.")

    column_char = input_str[0].lower()
    row_char = input_str[1]

    if column_char < 'a' or column_char > 'h':
        raise ValueError("Invalid column. Must be between 'a' and 'h'.")
    
    if row_char < '1' or row_char > '8':
        raise ValueError("Invalid row. Must be between '1' and '8'.")

    column = ord(column_char) - ord('a') + 1
    row = int(row_char)

    return ChessPosition(row, column)