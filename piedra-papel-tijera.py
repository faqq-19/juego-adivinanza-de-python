#Colocar el nombre en la segunda solicitud
#Lo ingresado sea lowerCase para que siempre compare minuscula con minuscula
#mas de un turno con while
cant_turnos = 0

victorias_j1 = 0
victorias_j2 = 0

name1 = input("Que haces papa? Como te llamas? ")
name2 = input("Que haces papa? Como te llamas? ")

while cant_turnos < 5:

    jugador1 = input(f"Entonces {name1}, piedra, papel o tijera?: ").lower
    jugador2 = input(f"{name2}y vos? piedra, papel o tijera?: ").lower

    cond1 = jugador1 == "piedra" and jugador2 == "tijera"
    cond2 = jugador1 == "papel" and jugador2 == "piedra"
    cond3 = jugador1 == "tijera" and jugador2 == "papel"

    if jugador1 == jugador2:
        print("Empatubi")
    elif cond1 or cond2 or cond3:
        print("ganaste", name1,", genio!")
        victorias_j1 += 1
    else: 
        print("ganaste", name2,", genio!")
        victorias_j2 += 1
    cant_turnos += 1

if victorias_j1 > victorias_j2:
    print("Ganaste!", name1, "Sos crack!")
if victorias_j2 > victorias_j1:
    print("Ganaste!", name2, "Sos crack!")
