
# Guess the Secret Number (Level 2): the player has a limited number of
# attempts to guess a number within a range. Invalid entries don't use up
# attempts, but too many in a row end the game.

# Fixed for now; Level 3 will generate it with random
SECRET_NUMBER = 55
MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 7
MAX_INVALID_STREAK = 3

attempts_used = 0
invalid_streak = 0
has_guessed = False

print(f'''
========== ADIVINA EL NÚMERO SECRETO ==========
Estoy pensando en un número del {MIN_NUMBER} al {MAX_NUMBER}.

Reglas:
- Tienes {MAX_ATTEMPTS} intentos para adivinarlo.
- Después de cada intento te diré si el número secreto es mayor o menor.
- Las entradas inválidas no gastan intentos, pero si cometes
  {MAX_INVALID_STREAK} seguidas, pierdes.
================================================
''')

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
        
        if guess < SECRET_NUMBER:
            print("El número secreto es mayor")
        elif guess > SECRET_NUMBER:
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
    print(f"¡Felicidades! Adivinaste el número {SECRET_NUMBER}. Intentos usados: {attempts_used}")
elif attempts_used == MAX_ATTEMPTS:
    print(f"Has alcanzado el número máximo de intentos. El número secreto era {SECRET_NUMBER}")
else:
    print(f"Has ingresado entradas inválidas {MAX_INVALID_STREAK} veces seguidas. El número secreto era {SECRET_NUMBER}")
