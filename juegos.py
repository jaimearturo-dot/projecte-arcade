import random

#Juego 1 - piedra, papel o tijera
def janken():
    print("Aqui esta tu juego de piedra, papel o tijera")

#Juego 2 - Adivina el numero
def nana():
    numero = random.randint(1,100)
    intentos = 0

    print("\n-- Adivina el numero--")

    while true:
        respuesta = int(input("introduce un numero del 1 al 100"))
        intentos += 1

        if respuesta > numero:
            print("Demasiado alto.")
        elif respuesta < numero:
            print("Demasiado bajo")
        else:
            print("¡Felicidades! Has acertado")
            print("Numero de intentos.", intentos)
            break

#Juego 3 - Tragaperras
def tragaperras():
    simbolos = ["🍒", "💀", "🍉", "⭐", "🍎"]
    print("\n=================================")
    print("            MINI TRAGAPERRAS")
    print("===================================")
    while True:
        jugar = input("\n¿Quieres tirar de la tragaperras? (S/N)").lower()

        if jugar == "N":
            print("¡Gracias por jugar!")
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
            print("Opcion incorrecta. Escribes S o N")
