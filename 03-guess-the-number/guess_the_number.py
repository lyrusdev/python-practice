
import random

# Guess the Secret Number (Level 3): generates a random secret number on every
# round. The player has limited attempts to guess it; invalid entries don't
# spend attempts, but too many in a row end the game.

# Game configuration constants
MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 7
MAX_INVALID_STREAK = 3
BANNER = f'''
========== ADIVINA EL NÚMERO SECRETO ==========
Estoy pensando en un número del {MIN_NUMBER} al {MAX_NUMBER}.

Reglas:
- Tienes {MAX_ATTEMPTS} intentos para adivinarlo.
- Después de cada intento te diré si el número secreto es mayor o menor.
- Las entradas inválidas no gastan intentos, pero si cometes
{MAX_INVALID_STREAK} seguidas, pierdes.
================================================
'''

play_again = True

# Main game loop: handles multiple rounds
while play_again:
    # Generate a new random number (inclusive of both bounds)
    secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)

    # Reset round counters and win flag
    attempts_used = 0
    invalid_streak = 0
    has_guessed = False

    print(BANNER)

    # Round loop: continues until the player wins, runs out of attempts, or hits the invalid limit
    while not has_guessed and attempts_used < MAX_ATTEMPTS and invalid_streak < MAX_INVALID_STREAK:
        user_input = input("Ingresa un número: ").strip()

        # isdigit() rejects letters, empty input and negatives (the "-" isn't a digit)
        if user_input.isdigit():
            guess = int(user_input)

            # Out-of-range numbers are invalid, same as text: they add to the streak but
            # don't spend an attempt
            if guess < MIN_NUMBER or guess > MAX_NUMBER:
                print(f"Entrada inválida: escribe un número del {MIN_NUMBER} al {MAX_NUMBER}")
                invalid_streak += 1
                print(f"Inválidos seguidos: {invalid_streak} de {MAX_INVALID_STREAK}")
                print()
                continue

            if guess < secret_number:
                print("El número secreto es mayor")
            elif guess > secret_number:
                print("El número secreto es menor")
            else:
                has_guessed = True

            # Count every valid guess once after evaluation, including the winning one
            attempts_used += 1
            # Any valid guess breaks the invalid streak, whether it wins or not
            invalid_streak = 0

            print(f"Intento {attempts_used} de {MAX_ATTEMPTS}")
        else:
            print(f"Entrada inválida: escribe un número del {MIN_NUMBER} al {MAX_NUMBER}")
            invalid_streak += 1
            print(f"Inválidos seguidos: {invalid_streak} de {MAX_INVALID_STREAK}")
        print()

    # Check has_guessed first: a win on the last attempt also reaches MAX_ATTEMPTS
    if has_guessed:
        print(f"¡Felicidades! Adivinaste el número {secret_number}. Intentos usados: {attempts_used}")
    elif attempts_used == MAX_ATTEMPTS:
        print(f"Has alcanzado el número máximo de intentos. El número secreto era {secret_number}")
    else:
        print(f"Has ingresado entradas inválidas {MAX_INVALID_STREAK} veces seguidas. El número secreto era {secret_number}")
    print()

    # Ask the player to replay, validating strict SI/NO input
    answer = ""
    while answer != "SI" and answer != "NO":
        answer = input("¿Quieres jugar otra partida? (SI / NO): ").strip().upper()

        if answer == "NO":
            play_again = False
        elif answer != "SI":
            print("Entrada inválida: ingrese (SI / NO)")
        print()