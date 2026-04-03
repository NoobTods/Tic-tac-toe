import pandas as pd
import os

def check_winner(board):
    winning_lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8), # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8), # columns
        (0, 4, 8), (2, 4, 6)             # diagonals
    ]
    for a, b, c in winning_lines:
        if board[a] == board[b] == board[c] and board[a] != 0:
            return board[a]
    if 0 not in board:
        return 0  # Match null
    return None  # La partie continue

def minimax(board, is_maximizing, alpha, beta):
    resultat = check_winner(board)
    if resultat is not None:
        return resultat
    
    if is_maximizing:
        best_score = -float('inf')
        for i in range(9):
            if board[i] == 0:
                board[i] = 1
                score = minimax(board, False, alpha, beta)
                board[i] = 0
                best_score = max(score, best_score)

                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
        return best_score
    else:
        best_score = float('inf')
        for i in range(9):
            if board[i] == 0:
                board[i] = -1
                score = minimax(board, True, alpha, beta)
                board[i] = 0
                best_score = min(score, best_score)

                beta = min(beta, best_score)
                if beta <= alpha:
                    break
        return best_score
    
all_states = {}

def generate_all_states(board, current_player):
    state_tuple = tuple(board)
    
    if state_tuple in all_states:
        return
    
    if current_player == 1 and check_winner(board) is None:
        resultat = minimax(list(board), True, -float('inf'), float('inf'))
        all_states[state_tuple] = resultat

    if check_winner(board) is not None:
        return
    
    for i in range(9):
        if board[i] == 0:
            board[i] = current_player
            generate_all_states(board, -current_player)
            board[i] = 0

def encode_and_save():
    data = []
    for board, outcome in all_states.items():
        row = []

        # Pour chaque case de 0 à 8, on crée deux colonnes
        for cell in board:
            row.append(1 if cell == 1 else 0) #ci_x : 1 si X est là
            row.append(1 if cell == -1 else 0) #ci_o : 1 si O est là

        row.append(1 if outcome == 1 else 0) #x_wins (1 si X gagne)
        row.append(1 if outcome == 0 else 0) #x_draw (1 si match nul)

        data.append(row)
    
    # Création des noms de colonnes : c0_x, c0_o, c1_x, c1_o...
    columns = []
    for i in range(9):
        columns.extend([f'c{i}_x', f'c{i}_o'])
    columns.extend(['x_wins', 'is_draw'])

    df = pd.DataFrame(data, columns=columns)

    os.makedirs('resources', exist_ok=True)

    df.to_csv('resources/dataset.csv', index=False)

if __name__ == "__main__":
    print("Génération du dataset en cours...")
    # On commence avec un plateau vide (9 zéros) et c'est au tour de X (1)
    generate_all_states([0]*9, 1) 
    encode_and_save()
    print(f"Terminé ! {len(all_states)} états ont été enregistrés.")