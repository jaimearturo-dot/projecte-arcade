import random
import robot

#Juego 1 - piedra, papel o tijera
def janken():
    #Aqui hacmos el menu del primer juego
    print("\n =--PIEDRA, PAPEL o TIJERAS--=")
    print("1.primero que llegue a 3 victorias")
    print("2.primero que llegue a 5 victorias")
    #Aqui seleccionamos el modo de juego basandonos en el numero
    modo = input("Seleccione el modo: ")
    #Aqui hacemos que "if" nos haga decir que ganaremos basandonos a en el modo de juego que hayamos pedido
    if modo == "1":
        limite = 3
    elif modo == "2":
        limite = 5
    else:
        print("Modo incorrecto") #Si hay un modo no deseado, lo haremos saber
        return
     #Aqui veremos cuantos puntos tiene cada "jugador"
    usuario = 0
    maquina = 0

    bot = robot.robot() #"robot.robot()" serain para que el archivo "robot" donde jugaria como el roval.

    while usuario < limite and maquina < limite: 
        print("\n puntuacion:")
        print("jugador:", usuario)
        print("Robot:", maquina)

        jugada = input(
            "\n Elije piedra, papel o tijera:"
        ).lower() #Aqui seleccionamos que opcion tirar y despues viene las opciones la cual se seleccionara dependiendo si vamos ganando o no.

        if jugada not in ["piedra", "papel", "tijera"]:
            print("Jugada incorrecta.")
            continue

        respuesta = bot.playing()
        print("El robot ha elegido:", respuesta)

        if jugada == respuesta:
            print("Empate")

        elif(
            (jugada == "piedra" and respuesta == "tijera") or
            (jugada == "papel" and respuesta == "piedra") or 
            (jugada == "tijera" and respuesta == "papel")
        ): # Aqui vemos como funcionan la jugadas
            print("El robot gana esta ronda")
            usuario +=1
        else:
            print("El robot gana esta ronda.")
            maquina +=1

    print("\n ==--RESULTADO FINAL--==")

    if usuario > robot:
        print("Has ganado la partida")
    else:
        print("El robot gana la aprtida")

#Juego 2 - Adivina el numero
def nana():
    numero = random.randint(1,100) #seleccionamos el rango de los numero que deberiamos acertar
    intentos = 0

    print("\n-- Adivina el numero--")

    while True:
        respuesta = int(input("introduce un numero del 1 al 100:"))
        intentos += 1
        #Aqui hacemos las opciones dependiendo que numero hayamos elejido, ya sea muy largo o muy corto
        if respuesta > numero: 
            print("Demasiado alto.")
        elif respuesta < numero:
            print("Demasiado bajo")
        else: 
            print("¡Felicidades! Has acertado")
            print("Numero de intentos.", intentos)
            break

#Juego 3 - Tragaperras
def tragaperras()
    simbolos = ["🍒", "💀", "🍉", "⭐", "🍎"]
    print("\n=================================")
    print("            MINI TRAGAPERRAS")
    print("===================================")
    while True:
        jugar = input("\n¿Quieres tirar de la tragaperras? (S/N):").strip().upper()
        if jugar == "N":
            print("¡Gracias por jugar!")
            exit()
        elif jugar == "S":
            resultado = [
                random.choice(simbolos),
                random.choice(simbolos),
                random.choice(simbolos)
            ]
            print("\n =-🎲RESULTADO🎲-=")
            print("---------------------")
            print(" "+"|".join(resultado))
            print("----------------------")

            if resultado[0] == resultado[1] == resultado[2]:
                print("¡¡JACKPOT¡¡")
                print("¡Has conseguido 3 simbolos iguales :O")

            elif (resultado[0] == resultado[1] or
                  resultado[0] == resultado[2] or
                  resultado[1] == resultado[2]):
                print("¡Bien! Tienes 2 simbolos iguales.")
            else:
                print("¡Mala suerte! no has ganado.")
    
        else:
            print("Bueno, gracias por jugar")