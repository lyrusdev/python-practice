
# Guess the Secret Number: asks the user for positive integers until they match
# the secret number, giving higher/lower hints and tracking total attempts.
SECRET_NUMBER = 55
attempt_count = 0
has_guessed = False

print('''
---------- BIENVENIDO/A A ADIVINA EL NÚMERO SECRETO ----------
TIENES QUE INGRESAR UN NÚMERO HASTA QUE SEA IGUAL AL NÚMERO SECRETO
EL SISTEMA TE DIRÁ SI EL NÚMERO INGRESADO DEBERÍA SER MÁS ALTO O MÁS BAJO QUE EL NÚMERO SECRETO
''')

while not has_guessed:
    user_input = input("Ingrese un número: ")
    
    # Validate that the input contains only digits (rejects letters and negatives)
    if user_input.isdigit():
        guess = int(user_input)
        
        # Reject zero without counting it as a valid attempt
        if guess == 0:
            print("Ingresa un número entero positivo")
            continue
        
        if guess < SECRET_NUMBER:
            print("Más alto")
        elif guess > SECRET_NUMBER:
            print("Más bajo")
        else:
            print(f"Felicidades, el número secreto era: {SECRET_NUMBER}")
            has_guessed = True
        
        # Count every valid guess once after evaluation, including the winning one
        attempt_count += 1
        print(f"Número de intentos: {attempt_count}")
    else:
        print("Ingresa un número entero positivo")
