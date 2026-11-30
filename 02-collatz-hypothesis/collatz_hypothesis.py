
# Collatz hypothesis: starting from a positive integer, repeat
# "halve it if even, 3n + 1 if odd" until it reaches 1.
# Prints every intermediate value and counts the steps.
steps = 0
number = input("Ingrese un número: ")

# Read as text first so letters, negatives and decimals are rejected
# before converting to int
if number.isdigit():
    number = int(number)
    
    # Checked after converting so "0" and "00" are both caught.
    # From 0 the sequence never reaches 1, so the loop would never end
    if number == 0:
        print("Valor inválido")
    else:
        while number != 1:
            if number % 2 == 0:
                number = number // 2
            else:
                number = 3 * number + 1
            print(number)
            steps += 1

        print(f"pasos = {steps}")
else:
    print("Valor inválido")