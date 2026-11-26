import juegos

print("=-BIENVENIDO A LA MINI MAQUINA ARCADE-=")
print("-Seleccione un modo de juego:")
print("1.Jugar piedra, papel o tijera.")
print("2.Jugar a Adivinar el numero.")
print("3.Jugar a tragaperras")
print("4.salida")
print("========================================")
opcion = input("Seleccione un juego: ")
#realisamos el menu de los juegos deseados
while opcion!="4":
    if opcion == "1":
        juegos.jacken()
    elif opcion == "2":
        juegos.nana()
    elif opcion == "3":
        juegos.tragaperras()
    elif opcion == "4":
        print("adiosito")
    else:
        print("eres tonto?, como elijes esta opcion subnormal.")
        print("=-BIENVENIDO A LA MINI MAQUINA ARCADE-=")
    print("-Seleccione un modo de juego:")
    print("1.Jugar piedra, papel o tijera.")
    print("2.Jugar a Adivinar el numero.")
    print("3.Jugar a tragaperras")
    print("4.salida")
    print("========================================")
    opcion = input("Seleccione un juego: ")