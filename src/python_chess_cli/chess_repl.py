from enum import Enum
from chess_engine.ChessGame import ChessGame
from chess_engine.ChessMove import ChessMove
from chess_engine.moves.InvalidMoveException import InvalidMoveException
from board_print import print_board
from input_to_position import input_to_position

RED = '\033[31m'
GREEN = '\033[32m'
RESET = '\033[0m'

class ChessRepl:
    
    def __init__(self):
        self.game = ChessGame()

    def run(self):

        print(f"{GREEN}Welcome to the Chess Game!{RESET}")

        while not self.game.game_over:
            # Display the board
            print_board(self.game)

            # Get user input for the next move
            move_input = input(f"{GREEN}Enter your move (e.g., e2 e4): {RESET}")
            if move_input.lower() in ["exit", "quit"]:
                print(f"{GREEN}Exiting the game.{RESET}")
                break
            try:
                from_pos, to_pos = move_input.split()
                move = ChessMove(input_to_position(from_pos), input_to_position(to_pos))

                # Make the move
                self.game.make_move(move)
                print(f"{GREEN}Moved from {from_pos} to {to_pos}.{RESET}")

            except ValueError as e:
                print(f"{RED}Error: {e}. Please enter a valid move.{RESET}")
            except InvalidMoveException as e:
                print(f"{RED}Invalid move: {e}.{RESET}")
        
        self.print_end_game_stats()

    def print_end_game_stats(self):
        winner = self.game.winner.name if self.game.winner else "No winner"
        if self.game.is_checkmate:
            print(f"{GREEN}Checkmate by {winner}! Game over.{RESET}")
        elif self.game.is_stalemate:
            print(f"{GREEN}Stalemate by {winner}. Game over.{RESET}")
        
        print(f"{GREEN}Total moves made: {len(self.game.move_history)}{RESET}")