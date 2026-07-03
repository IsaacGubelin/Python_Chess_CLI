from chess_engine.ChessGame import ChessGame
from chess_engine.ChessPosition import ChessPosition
from chess_engine.ChessPiece import PieceType, PieceColor


PIECE_SYMBOLS = {
    (PieceType.PAWN, PieceColor.WHITE): "P",
    (PieceType.PAWN, PieceColor.BLACK): "p",
    (PieceType.ROOK, PieceColor.WHITE): "R",
    (PieceType.ROOK, PieceColor.BLACK): "r",
    (PieceType.KNIGHT, PieceColor.WHITE): "N",
    (PieceType.KNIGHT, PieceColor.BLACK): "n",
    (PieceType.BISHOP, PieceColor.WHITE): "B",
    (PieceType.BISHOP, PieceColor.BLACK): "b",
    (PieceType.QUEEN, PieceColor.WHITE): "Q",
    (PieceType.QUEEN, PieceColor.BLACK): "q",
    (PieceType.KING, PieceColor.WHITE): "K",
    (PieceType.KING, PieceColor.BLACK): "k"
}


def print_board(game: ChessGame):
    """
    Print the current state of the chess board to the console.
    """
    board = game.board
    size = ChessPosition.GRID_SIZE
    column_labels = f"     {"   ".join(chr(ord("A") + i) for i in range(size))}"
    horizontal_border = f"   +{"---+" * size}"

    print(column_labels)
    print(horizontal_border)
    for row in range(size, 0, -1):
        row_pieces = []
        for col in range(1, size + 1):
            piece = board.get_piece(ChessPosition(row, col))
            row_pieces.append(PIECE_SYMBOLS[(piece.type, piece.color)] if piece else " ")
        print(f"{row:>2} | " + " | ".join(row_pieces) + " |")
        print(horizontal_border)
    print(column_labels)

if __name__ == "__main__":
    g = ChessGame()
    print_board(g)