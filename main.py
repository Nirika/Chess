
import pygame
import chess
import sys

# ---------------- INITIALIZATION ----------------

pygame.init()

BOARD_SIZE = 640
PANEL_WIDTH = 280
WIDTH = BOARD_SIZE + PANEL_WIDTH
HEIGHT = 640
SQ = BOARD_SIZE // 8

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Chess Performance Analyzer")

clock = pygame.time.Clock()

# ---------------- COLORS ----------------

LIGHT = (240, 217, 181)
DARK = (181, 136, 99)
WHITE = (255, 255, 255)
BLACK = (30, 30, 30)
GREEN = (80, 180, 100)
GRAY = (220, 220, 220)
BLUE = (60, 100, 180)

# ---------------- FONTS ----------------

piece_font = pygame.font.SysFont("segoeuisymbol", 48)
title_font = pygame.font.SysFont("Arial", 24, bold=True)
font = pygame.font.SysFont("Arial", 17)
small_font = pygame.font.SysFont("Arial", 15)

# ---------------- GAME DATA ----------------

game = chess.Board()
selected = None
history = []

pieces = {
    "K": "♔", "Q": "♕", "R": "♖",
    "B": "♗", "N": "♘", "P": "♙",
    "k": "♚", "q": "♛", "r": "♜",
    "b": "♝", "n": "♞", "p": "♟"
}

# ---------------- DRAW BOARD ----------------

def draw_board():

    for row in range(8):
        for col in range(8):

            color = LIGHT if (row + col) % 2 == 0 else DARK

            pygame.draw.rect(
                screen,
                color,
                (col * SQ, row * SQ, SQ, SQ)
            )

    # Selected square
    if selected is not None:

        col = chess.square_file(selected)
        row = 7 - chess.square_rank(selected)

        pygame.draw.rect(
            screen,
            GREEN,
            (col * SQ, row * SQ, SQ, SQ),
            5
        )

        # Highlight legal destinations
        for move in game.legal_moves:

            if move.from_square == selected:

                x = chess.square_file(move.to_square) * SQ
                y = (7 - chess.square_rank(move.to_square)) * SQ

                pygame.draw.circle(
                    screen,
                    GREEN,
                    (x + SQ // 2, y + SQ // 2),
                    10
                )

    # Draw pieces
    for square in chess.SQUARES:

        piece = game.piece_at(square)

        if piece:

            col = chess.square_file(square)
            row = 7 - chess.square_rank(square)

            symbol = pieces[piece.symbol()]

            color = BLACK if piece.color else WHITE

            image = piece_font.render(symbol, True, color)

            screen.blit(
                image,
                (col * SQ + 10, row * SQ + 5)
            )


# ---------------- DRAW SIDE PANEL ----------------

def draw_panel():

    pygame.draw.rect(
        screen,
        GRAY,
        (BOARD_SIZE, 0, PANEL_WIDTH, HEIGHT)
    )

    title = title_font.render(
        "CHESS ANALYZER",
        True,
        BLACK
    )

    screen.blit(title, (BOARD_SIZE + 15, 20))

    pygame.draw.line(
        screen,
        BLACK,
        (BOARD_SIZE + 10, 55),
        (WIDTH - 10, 55),
        2
    )

    # Move history
    label = font.render("MOVE HISTORY", True, BLUE)
    screen.blit(label, (BOARD_SIZE + 15, 75))

    y = 110

    for i in range(0, len(history), 2):

        white = history[i]

        black = history[i + 1] if i + 1 < len(history) else ""

        text = font.render(
            f"{i // 2 + 1}. {white}   {black}",
            True,
            BLACK
        )

        screen.blit(text, (BOARD_SIZE + 15, y))

        y += 27

        if y > 470:
            break

    # Game status
    if game.is_checkmate():
        status = "CHECKMATE"
    elif game.is_stalemate():
        status = "STALEMATE"
    elif game.is_check():
        status = "CHECK!"
    elif game.is_game_over():
        status = "GAME DRAWN"
    else:
        status = "WHITE TO MOVE" if game.turn else "BLACK TO MOVE"

    status_text = font.render(status, True, BLUE)

    screen.blit(
        status_text,
        (BOARD_SIZE + 15, 520)
    )

    instructions = [
        "Controls:",
        "Click piece and destination",
        "R - Restart game",
        "ESC - Exit game"
    ]

    y = 555

    for item in instructions:

        text = small_font.render(item, True, BLACK)

        screen.blit(text, (BOARD_SIZE + 15, y))

        y += 20


# ---------------- HANDLE MOUSE ----------------

def handle_mouse(position):

    global selected

    if game.is_game_over():
        return

    x, y = position

    if x >= BOARD_SIZE or y >= BOARD_SIZE:
        return

    col = x // SQ
    row = y // SQ

    square = chess.square(col, 7 - row)

    if selected is None:

        piece = game.piece_at(square)

        if piece and piece.color == game.turn:
            selected = square

    else:

        move = chess.Move(selected, square)

        piece = game.piece_at(selected)

        # Automatic queen promotion
        if piece and piece.piece_type == chess.PAWN:
            if chess.square_rank(square) in (0, 7):
                move.promotion = chess.QUEEN

        if move in game.legal_moves:

            notation = game.san(move)

            game.push(move)

            history.append(notation)

            selected = None

        else:

            clicked_piece = game.piece_at(square)

            if clicked_piece and clicked_piece.color == game.turn:
                selected = square
            else:
                selected = None


# ---------------- RESTART ----------------

def restart_game():

    global game, selected, history

    game = chess.Board()

    selected = None

    history = []


# ---------------- MAIN LOOP ----------------

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False
            break

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:
                handle_mouse(event.pos)

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r:
                restart_game()

            elif event.key == pygame.K_ESCAPE:
                running = False
                break

    if not running:
        break

    screen.fill(WHITE)

    draw_board()

    draw_panel()

    pygame.display.flip()

    clock.tick(60)


# ---------------- EXIT ----------------

pygame.quit()
sys.exit()
