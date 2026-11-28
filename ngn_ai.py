import chess
import random

def eval_slaughter_move(board, move):
    score = 0

    values = {
        chess.PAWN: 1,
        chess.KNIGHT: 3,
        chess.BISHOP: 3,
        chess.ROOK: 5,
        chess.QUEEN: 9,
        chess.KING: 100
    }

    # Reward capturing pieces
    if board.is_capture(move):
        if board.is_en_passant(move):
            score += values[chess.PAWN]
        else:
            captured = board.piece_at(move.to_square)

            if captured:
                score += values[captured.piece_type]

    # Make the move temporarily
    board.push(move)

    # Check whether our moved piece is attacked
    piece = board.piece_at(move.to_square)

    if piece and board.is_attacked_by(board.turn, move.to_square):
        score -= values[piece.piece_type] * 2

    board.pop()

    return score


def haii_ai(board):
    moves = list(board.legal_moves)

    if not moves:
        return None

    scored = [
        (eval_slaughter_move(board, move), move)
        for move in moves
    ]

    scored.sort(reverse=True, key=lambda x: x[0])

    # Pick randomly among the three best moves
    best_moves = scored[:3]

    return random.choice(best_moves)[1]
