import math
import os
import time

def clear_screen():
    """Limpia la pantalla (funciona en Mac/Linux/Windows)"""
    os.system('clear' if os.name == 'posix' else 'cls')

def winner(board):
    """Verifica si hay un ganador en el tablero"""
    combos = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for (a,b,c) in combos:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    return None

def available_moves(board):
    """Retorna lista de movimientos disponibles"""
    return [i for i, spot in enumerate(board) if spot == " "]

def print_board(board):
    """Muestra el tablero de manera visual"""
    print("\n   |   |   ")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("___|___|___")
    print("   |   |   ")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("___|___|___")
    print("   |   |   ")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("   |   |   \n")

def print_numbered_board():
    """Muestra el tablero con números para referencia"""
    print("Posiciones del tablero:")
    print("\n   |   |   ")
    print(" 0 | 1 | 2 ")
    print("___|___|___")
    print("   |   |   ")
    print(" 3 | 4 | 5 ")
    print("___|___|___")
    print("   |   |   ")
    print(" 6 | 7 | 8 ")
    print("   |   |   \n")

def minimax(board, depth, is_maximizing):
    """Algoritmo minimax mejorado"""
    win = winner(board)
    if win == "X": return 1
    if win == "O": return -1
    if " " not in board: return 0
    
    if is_maximizing:
        best = -math.inf
        for move in available_moves(board):
            board[move] = "X"
            val = minimax(board, depth+1, False)
            board[move] = " "
            best = max(best, val)
        return best
    else:
        best = math.inf
        for move in available_moves(board):
            board[move] = "O"
            val = minimax(board, depth+1, True)
            board[move] = " "
            best = min(best, val)
        return best

def get_best_move(board):
    """Encuentra el mejor movimiento para la IA (X)"""
    best_val = -math.inf
    best_move = None
    
    print("🤖 IA pensando...")
    time.sleep(1)  # Pausa dramática 😄
    
    for move in available_moves(board):
        board[move] = "X"
        move_val = minimax(board, 0, False)
        board[move] = " "
        
        if move_val > best_val:
            best_val = move_val
            best_move = move
    
    return best_move

def get_player_move(board):
    """Obtiene el movimiento del jugador humano"""
    while True:
        try:
            move = int(input("Tu turno (O). Escoge posición (0-8): "))
            if move < 0 or move > 8:
                print("❌ Por favor escoge un número entre 0 y 8")
                continue
            if board[move] != " ":
                print("❌ Esa posición ya está ocupada")
                continue
            return move
        except ValueError:
            print("❌ Por favor ingresa un número válido")

def is_board_full(board):
    """Verifica si el tablero está lleno"""
    return " " not in board

def play_game():
    """Función principal del juego"""
    board = [" "] * 9
    game_over = False
    
    clear_screen()
    print("🎮 ¡Bienvenido al Tic-Tac-Toe!")
    print("Tú eres 'O' y la IA es 'X'")
    print("La IA juega con minimax (¡es muy inteligente!)")
    print_numbered_board()
    
    # Preguntar quién empieza
    while True:
        start = input("¿Quieres empezar tú? (s/n): ").lower()
        if start in ['s', 'si', 'y', 'yes']:
            player_turn = True
            break
        elif start in ['n', 'no']:
            player_turn = False
            break
        else:
            print("Por favor responde 's' o 'n'")
    
    while not game_over:
        clear_screen()
        print_board(board)
        
        if player_turn:
            # Turno del jugador
            move = get_player_move(board)
            board[move] = "O"
            
            # Verificar si el jugador ganó
            if winner(board) == "O":
                clear_screen()
                print_board(board)
                print("🎉 ¡Felicidades! ¡Ganaste!")
                game_over = True
                break
                
        else:
            # Turno de la IA
            move = get_best_move(board)
            board[move] = "X"
            print(f"🤖 IA eligió posición: {move}")
            
            # Verificar si la IA ganó
            if winner(board) == "X":
                clear_screen()
                print_board(board)
                print("🤖 La IA ganó. ¡Inténtalo de nuevo!")
                game_over = True
                break
        
        # Verificar empate
        if is_board_full(board):
            clear_screen()
            print_board(board)
            print("🤝 ¡Empate! Ambos jugaron muy bien.")
            game_over = True
            break
            
        # Cambiar turno
        player_turn = not player_turn
        
        if not player_turn:
            input("Presiona Enter para que la IA haga su movimiento...")

def main():
    """Función principal con menú"""
    while True:
        clear_screen()
        print("🎮 TIC-TAC-TOE CON IA")
        print("=" * 25)
        print("1. Jugar nueva partida")
        print("2. Ver cómo funciona minimax")
        print("3. Salir")
        
        choice = input("\nElige una opción (1-3): ")
        
        if choice == "1":
            play_game()
        elif choice == "2":
            explain_minimax()
        elif choice == "3":
            print("👋 ¡Gracias por jugar!")
            break
        else:
            print("❌ Opción inválida")
            time.sleep(1)
        
        input("\nPresiona Enter para continuar...")

def explain_minimax():
    """Explica cómo funciona minimax con un ejemplo"""
    clear_screen()
    print("🧠 CÓMO FUNCIONA MINIMAX")
    print("=" * 30)
    
    # Tablero de ejemplo
    example_board = ["X", "O", " ", " ", "X", " ", " ", " ", "O"]
    
    print("Ejemplo con este tablero:")
    print_board(example_board)
    
    print("La IA (X) analiza cada movimiento posible:")
    available = available_moves(example_board)
    
    for i, move in enumerate(available):
        test_board = example_board.copy()
        test_board[move] = "X"
        score = minimax(test_board, 0, False)
        
        print(f"Movimiento {move}: puntaje = {score}")
        if score == 1:
            print("  ↳ 🎯 ¡Este movimiento lleva a la victoria!")
        elif score == 0:
            print("  ↳ 🤝 Este movimiento lleva a empate")
        else:
            print("  ↳ ❌ Este movimiento puede llevar a derrota")
    
    best = get_best_move(example_board.copy())
    print(f"\n🧠 La IA escoge posición {best} (la mejor opción)")

if __name__ == "__main__":
    main()