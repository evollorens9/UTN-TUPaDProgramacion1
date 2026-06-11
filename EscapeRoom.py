#Variables inciales

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0

#Variables Obligatorias

nombre_del_agente=input("ingrese su nombre: ")
while True:
    if nombre_del_agente.isalpha():
        break
    else:
        print("---ERROR, no esta permitido numeros ni caracteres especiales---")
    nombre_del_agente=input("Ingrese su nombre porfavor: ")

#Validar Opciones de Menu y cualquier numero pedido

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma:
    print(f"\n energia: {energia} | tiempo: {tiempo} | cerraduras abiertas: {cerraduras_abiertas}/3 | alarma: {alarma}")
    opciones = ""
    while not opciones.isdigit() or opciones not in ("1", "2", "3"):
        print("1-Forzar cerradura.")
        print("2-Hackear Panel.")
        print("3-Descansar.")
        opciones=input("Ingrese una de las 3 opciones: ")
        
    if opciones == "1":
        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1
        if forzar_seguidas == 3:
         alarma = True
         forzar_seguidas = 0
         print("¡Cerradura trabada! Se activo la alarma.")
        
        elif energia < 40:
                num = ""
                while not num.isdigit() or num not in ("1", "2", "3"):
                    num=input("Riego de alarma, ingrese un numero del 1 al 3: ")
                if num == "3":
                    alarma = True
                    print("¡ALARMA ACTIVADA!")
                else:
                    cerraduras_abiertas += 1
                    print("Cerradura abierta.")
        else:
            cerraduras_abiertas += 1
            print("Cerradura abierta.")
    elif opciones == "2":
        energia -= 10
        tiempo -= 3
        forzar_seguidas = 0
        for i in range (1 , 5):
            codigo_parcial += "A"
            print (f"paso {i}/4 - codigo parcial: {codigo_parcial}")
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas +=1 
            print("Se a abierto una cerradura")
        
    elif opciones == "3":
        forzar_seguidas = 0
        energia += 15
        if energia > 100:
            energia=100
        tiempo -= 1
        if alarma == True:
            energia -= 10
            print("¡ALARMA ACTIVDA, se a cosumido energia.")
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Sistema bloqueado. ¡Perdiste!")
        break
    if alarma and tiempo > 3:
        break
            
if cerraduras_abiertas == 3:
    print("¡VICTORIA!")
elif energia <=0 or tiempo <= 0:
    print("¡DERROTA!")
else:
    print("Derrota por alarma.")



        