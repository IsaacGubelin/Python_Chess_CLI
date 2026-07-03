from chess_engine.ChessGame import ChessGame
from chess_engine.ChessPosition import ChessPosition


if __name__ == "__main__":

    print("Welcome to the Chess Game!")

    g = ChessGame()
    print(str(g.board.get_piece(ChessPosition(1, 1))))
