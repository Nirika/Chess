import chess
import pandas as pd

board = chess.Board()
moves_data = []

print("Chess Data Collection Started!")
print("Enter moves in UCI format (e2e4).")
print("Type 'exit' to finish.\n")

move_number = 1

while not board.is_game_over():
    move = input(f"Move {move_number}: ")

    if move.lower() == "exit":
        break

    try:
        chess_move = chess.Move.from_uci(move)

        if chess_move not in board.legal_moves:
            print("Illegal move! Try again.")
            continue

        player = "White" if board.turn else "Black"

        board.push(chess_move)

        moves_data.append({
            "Move": move_number,
            "Player": player,
            "Move_UCI": move,
            "Position": board.fen()
        })

        # Save after every successful move
        pd.DataFrame(moves_data).to_csv(
            "chess_analysis.csv", index=False
        )

        print("Move saved successfully!")
        move_number += 1

    except ValueError:
        print("Invalid move format!")

print("\nChess Data Saved Successfully!")
print("Total moves:", len(moves_data))