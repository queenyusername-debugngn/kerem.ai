import chess
import os
from ai import haii_ai
import random
import pygame

board = chess.Board()


def ouu_invalid():
    music_folder = os.path.expanduser("~/Downloads")
    mp3_files = []

    for root, dirs, files in os.walk(music_folder):
        for filename in files:
            if filename.lower().endswith(".mp3"):
                path = os.path.join(root, filename)
                mp3_files.append(path)

    if not mp3_files:
        print("No MP3 files found!")
        return

    try:
        pygame.mixer.init()

        selected_s = random.choice(mp3_files)
        pygame.mixer.music.load(selected_s)
        pygame.mixer.music.play()

        clock = pygame.time.Clock()

        while pygame.mixer.music.get_busy():
            clock.tick(10)

    except pygame.error as e:
        print("Music error:", e)


while not board.is_game_over():
    print(board)
    print()

    if board.turn == chess.WHITE:
        move = input("Your move (eg e2e4): ").strip()

        try:
            board.push_uci(move)

        except ValueError:
            print("Invalid move!")
            ouu_invalid()
            continue

    else:
        move = haii_ai(board)

        if move is None:
            break

        print("KeremAI:", move)
        board.push(move)

print("oUU overr", board.result())