print("╔══╗─╔══╗╔═══╗╔╗─╔╗╔╗╔╗╔═══╗╔╗─╔╗╔══╗╔══╗─╔══╗──────╔══╗───╔╗──╔══╗───╔══╗╔═══╗╔═══╗╔╗─╔╗╔══╗───╔══╗─╔═══╗╔╗─────╔═══╗╔╗──╔══╗╔══╗─╔══╗╔══╗╔══╗─╔══╗╔═══╗")
print("║╔╗║─╚╗╔╝║╔══╝║╚═╝║║║║║║╔══╝║╚═╝║╚╗╔╝║╔╗╚╗║╔╗║──────║╔╗║───║║──║╔╗║───║╔╗║║╔═╗║║╔══╝║╚═╝║║╔╗║───║╔╗╚╗║╔══╝║║─────║╔══╝║║──║╔╗║║╔╗╚╗╚╗╔╝║╔╗║║╔╗╚╗║╔╗║║╔═╗║")
print("║╚╝╚╗─║║─║╚══╗║╔╗─║║║║║║╚══╗║╔╗─║─║║─║║╚╗║║║║║──────║╚╝║───║║──║╚╝║───║╚╝║║╚═╝║║╚══╗║╔╗─║║╚╝║───║║╚╗║║╚══╗║║─────║║╔═╗║║──║╚╝║║║╚╗║─║║─║╚╝║║║╚╗║║║║║║╚═╝║")
print("║╔═╗║─║║─║╔══╝║║╚╗║║╚╝║║╔══╝║║╚╗║─║║─║║─║║║║║║──────║╔╗║───║║──║╔╗║───║╔╗║║╔╗╔╝║╔══╝║║╚╗║║╔╗║───║║─║║║╔══╝║║─────║║╚╗║║║──║╔╗║║║─║║─║║─║╔╗║║║─║║║║║║║╔╗╔╝")
print("║╚═╝║╔╝╚╗║╚══╗║║─║║╚╗╔╝║╚══╗║║─║║╔╝╚╗║╚═╝║║╚╝║──────║║║║───║╚═╗║║║║───║║║║║║║║─║╚══╗║║─║║║║║║───║╚═╝║║╚══╗║╚═╗───║╚═╝║║╚═╗║║║║║╚═╝║╔╝╚╗║║║║║╚═╝║║╚╝║║║║║─")
print("╚═══╝╚══╝╚═══╝╚╝─╚╝─╚╝─╚═══╝╚╝─╚╝╚══╝╚═══╝╚══╝──────╚╝╚╝───╚══╝╚╝╚╝───╚╝╚╝╚╝╚╝─╚═══╝╚╝─╚╝╚╝╚╝───╚═══╝╚═══╝╚══╝───╚═══╝╚══╝╚╝╚╝╚═══╝╚══╝╚╝╚╝╚═══╝╚══╝╚╝╚╝─")

nombre=input("---Inserte su nombre: ")
while not nombre.isalpha():
    print("ERROR, en el nombre solo pueden ir letras")
    nombre=input("---Inserte su nombre: ---")

#Estadisticas iniciales

vida_jugador = 100
vida_enemigo = 100
pociones = 3
daño_pesado = 15
daño_enemigo = 12
turno_jugador = True

print("====INICIO DEL COMBATE.====")

while vida_jugador > 0 and vida_enemigo > 0:
    print(f"\n {nombre} (hp:{vida_jugador}) VS Enemigo (hp:{vida_enemigo}) | Pociones: {pociones}")

    print("Elige una accion")
    print("1-Ataque pesado.")
    print("2-Rafaga veloz.")
    print("3-Curar.")

    opcion=input("Opcion: ")
    while not opcion.isdigit() or opcion not in ("1", "2", "3"):
        print("ERROR, ingrese una de las 3 opciones.")
        opcion=input("Opcion:")
    
    if opcion == "1":
        if vida_enemigo > 20:
            daño_final: float = daño_pesado * 1.5
            print(f"\Golpe critico, atacaste al enemigo por {daño_final} puntos de daño.")
        else:
            daño_final=daño_pesado
            print(f"Atacaste al enemigo por {daño_final} puntos de daño")
        vida_enemigo -= daño_final
    
    elif opcion == "2":
        print(">>> Inicio de rafaga de golpes!")
        for golpe in range (3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño.")
    
    elif opcion == "3":
        if vida_jugador > 0:
            vida_jugador += 30
            pociones -= 1
            print(f"¡Uso una pocion, recuperaste 30 HP. Pociones restantes: {pociones}")
        else:
            print("¡No le quedan mas pociones!")
    
    if vida_jugador > 0:
        vida_jugador -= daño_enemigo
        print(f">>> ¡El enemigo contraataca por {daño_enemigo} puntos!")
    print("===NUEVO TURNO===")

if vida_jugador > 0:
    print(F"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caido en combate.")