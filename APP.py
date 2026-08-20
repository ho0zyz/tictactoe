from flask import Flask, request, jsonify
import os

app = Flask(__name__)

board = ['' for _ in range(9)]
current_player = 'X'
winner = None

WINNING_COMBINATIONS = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6]
]

def check_winner():
    for combo in WINNING_COMBINATIONS:
        if board[combo[0]] and board[combo[0]] == board[combo[1]] == board[combo[2]]:
            return board[combo[0]]
    if '' not in board:
        return 'Draw'
    return None

@app.route('/')
def index():
    return {
        'board': board,
        'current_player': current_player,
        'winner': winner
    }

@app.route('/move', methods=['POST'])
def make_move():
    global current_player, winner
    data = request.get_json()
    position = data.get('position')

    if winner or board[position] or position < 0 or position > 8:
        return jsonify({'error': 'Invalid move'}), 400

    board[position] = current_player
    winner = check_winner()

    if not winner:
        current_player = 'O' if current_player == 'X' else 'X'

    return jsonify({
        'board': board,
        'current_player': current_player,
        'winner': winner
    })

@app.route('/reset', methods=['POST'])
def reset():
    global board, current_player, winner
    board = ['' for _ in range(9)]
    current_player = 'X'
    winner = None
    return jsonify({
        'board': board,
        'current_player': current_player,
        'winner': winner
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
