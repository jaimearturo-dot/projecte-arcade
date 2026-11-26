import juegos
#realisamos el menu de los juegos deseados
while True: 
    print("=-BIENVENIDO A LA MINI MAQUINA ARCADE-=")
    print("-Seleccione un modo de juego:")
    print("1.Jugar piedra, papel o tijera.")
    print("2.Jugar a Adivinar el numero.")
    print("3.Jugar a tragaperras")
    print("4.salida")
    print("========================================")
#selecciona una de las opciones 
Opciones = input("seleccione un juego: ").lower()
if opcion == "1":
    juegos.jacken()
elif opcion == "2":
    juegos.nana()
elif opcion == "3":
    juegos.tragaperras()
elif opcion == "s":
    print("adiosito")
    break

else:
    print("eres tonto?, como elijes esta opcion subnormal.")
