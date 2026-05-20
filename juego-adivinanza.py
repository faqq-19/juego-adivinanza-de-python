
from ctypes import cast
from operator import truediv
import random


numero_secreto = random.randint(1,101)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("Adivina el numerubi")

while not adivinado and cant_intentos < cant_max_intentos:
    numero = int(input("Pone un numero del 1 a 100: "))
    
    if numero == numero_secreto:
        print("GENIO!")
        adivinado = True
    elif numero < numero_secreto:
        print("Un poco mas alto el numero gambeon")
    else: 
        print("Un poco mas bajo gambeon")

    cant_intentos += 1

if not cant_intentos < cant_max_intentos:
    print("Lastima Gambeon, para la prox sera jijo")