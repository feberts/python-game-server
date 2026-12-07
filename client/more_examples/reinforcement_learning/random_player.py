#!/usr/bin/env python3
"""
Tic-tac-toe random player.

This client joins a game and performs random (but legal) moves. Use this client
in combination with learner.py.
"""

import random

from game_server_api import GameServerAPI

game = GameServerAPI(server='127.0.0.1', port=4711)
my_id = game.join(game='TicTacToe', session='training')

def random_move(board):
    vacant = [i for i in range(9) if board[i] == -1]
    return random.choice(vacant)

while True:
    state = game.state()

    if my_id in state['current']:
        pos = random_move(state['board'])
        game.move(position=pos)
