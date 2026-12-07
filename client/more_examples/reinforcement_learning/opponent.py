#!/usr/bin/env python3
"""
Tic-tac-toe opponent.

This client joins a game and uses the same reinforcement learning method as the
agent. Use this client in combination with learner.py.
"""

from game_server_api import GameServerAPI
from menace import MENACE

game = GameServerAPI(server='127.0.0.1', port=4711)
my_id = game.join(game='TicTacToe', session='training')

menace = MENACE()

while True:
    # play a single game:
    state = game.state()

    while not state['gameover']:
        if my_id in state['current']:
            pos = menace.move(state['board'])
            game.move(position=pos)

        state = game.state()

    # let menace know about the outcome:
    winner = state['winner']
    if winner == my_id:
        menace.win()
    elif winner is None:
        menace.draw()
    else:
        menace.loss()
