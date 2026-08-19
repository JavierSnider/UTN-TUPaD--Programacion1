print("EJERCICIO 1 - CAJA DEL KIOSCO")

#Pedir nombre del cliente
nombre = input("Nombre del cliente: ")

#Validar que no esté vacío y que tenga solo letras
while nombre == "" or not nombre.isalpha():
    print("Error: ingrese solo letras y no deje el nombre vacio.")
    nombre = input("Nombre del cliente: ")

#Pedir cantidad de productos
cantidad = input("Cantidad de productos: ")

#Validar que sea un número entero positivo
while not cantidad.isdigit() or int(cantidad) <= 0:
    print("Error: ingrese un numero entero positivo.")
    cantidad = input("Cantidad de productos: ")

cantidad = int(cantidad)

#Acumuladores
total_sin_descuentos = 0
total_con_descuentos = 0

#Repetir por cada producto
for i in range(1, cantidad + 1):
    #Pedir precio
    precio = input("Producto " + str(i) + " - Precio: ")

    #Validar que el precio sea entero
    while not precio.isdigit():
            print("Error: ingrese un precio entero.")
            precio = input("Producto " + str(i) + " - Precio: ")
    
    precio = int(precio)

    #Sumar el precio sin descuento
    total_sin_descuentos += precio

    #Preguntar si tiene descuento 
    descuento = input("Descuento (S/N): ").lower()

    #Validar S o N
    while descuento != "s" and descuento != "n":
            print("Error: ingrese S o N.")
            descuento = input("Descuento (S/N): ").lower()

    #Si tiene descuento, aplicar 10%
    total_sin_descuentos += precio

    if descuento == "s":
        precio_final = precio * 0.90
    else:
        precio_final = precio

    total_con_descuentos += precio_final

#Calcular ahorro total y promedio por producto
ahorro = total_sin_descuentos - total_con_descuentos
promedio = total_con_descuentos / cantidad

#Mostrar resultados
print(f"Total sin descuentos: ${total_sin_descuentos:.2f}")
print(f"Total con descuentos: ${total_con_descuentos:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

print("EJERCICIO 2 - ACCESO AL CAMPUS Y MENU SEGURO")

#Credenciales correctas
usuario_correcto = "alumno"
clave_correcta = "python123"

#Contador de intentos
intentos = 1

#Indicar si logró ingresar
acceso_concedido = False

#Login - Máximo 3 intentos
while intentos <= 3:
    print("Intento", intentos, "/3")

    usuario = input("Usuario: ")
    clave = input("Clave: ")

    #Comparamos usuario y clave
    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
        #Sale solamente del while del login
        break

    else:
        print("Error: credenciales inválidas.")
        intentos += 1


#Si falló los 3 intentos
if acceso == False:
    print("Cuenta bloqueada.")

#Si ingresó correctamente
else:
    opcion = 0

    while opcion != "4":
        print("1) Estado")
        print("2) Cambiar clave")
        print("3) Mensaje")
        print("4) Salir")

        opcion_texto = input("Opción: ")

        #Validar que sea un número
        if not opcion_texto.isdigit():
            print("Error: ingrese un número válido.")
            continue

        #Después de validar lo convertimos a entero
        opcion = int(opcion_texto)

        #Validar que esté entre 1 y 4
        if opcion < 1 or opcion > 4:
            print("Error: opción fuera de rango.")
            continue

        #Opción 1 - Estado
        if opcion == 1:
            print("Inscripto")

        #Opción 2 - Cambiar clave
        elif opcion == 2:

            nueva_clave = input("Ingrese nueva clave: ")
            confirmar_clave = input("Confirme nueva clave: ")

            #Primero verificamos el mínimo de caracteres
            if len(nueva_clave) < 6:
                print("Error: la clave debe tener mínimo 6 caracteres.")

            #Después verificamos que coincidan
            elif nueva_clave != confirmar_clave:
                print("Error: las claves no coinciden.")

            else:
                clave_correcta = nueva_clave
                print("Clave modificada correctamente.")

        #Opción 3 - Mensaje
        elif opcion == 3:
            print("Seguí practicando, cada ejercicio te hace mejorar.")

        #Opción 4 - Salir
        elif opcion == 4:
            print("Saliendo del sistema.")
            break

print("EJERCICIO 3 - AGENDA DE TURNOS CON NOMBRES")

# Cada variable representa un turno."" significa que el turno está libre.
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

#Pedir nombre del operador
operador = input("Ingrese nombre del operador: ")

#Se repite mientras no contenga solo letras
while not operador.isalpha():
    print("Error: el nombre debe contener solo letras.")
    operador = input("Ingrese nombre del operador: ")

print("Bienvenido", operador)

#Menú principal
opcion = ""

while opcion != "5":
    print("----- AGENDA DE TURNOS -----")
    print("1) Reservar turno")
    print("2) Cancelar turno")
    print("3) Ver agenda del día")
    print("4) Ver resumen general")
    print("5) Cerrar sistema")

    opcion = input("Opción: ")

    #Validamos que sea un número
    if not opcion.isdigit():
        print("Error: debe ingresar un número.")
        continue

    opcion = int(opcion)

    #Validamos que esté entre 1 y 5
    if opcion < 1 or opcion > 5:
        print("Error: opción fuera de rango.")
        continue

    #Opción 1 - Reservar turno
    if opcion == 1:

        dia = input("Ingrese día (1=Lunes, 2=Martes): ")

        #Validamos el día
        if not dia.isdigit():
            print("Error: debe ingresar un número.")
            continue

        dia = int(dia)

        if dia < 1 or dia > 2:
            print("Error: día incorrecto.")
            continue

        paciente = input("Nombre del paciente: ")

        #Validamos que sean solo letras
        if not paciente.isalpha():
            print("Error: el nombre debe contener solo letras.")
            continue

        #Lunes
        if dia == 1:
            #Verificamos que el paciente no tenga turno
            if (paciente == lunes1 or paciente == lunes2 or
                paciente == lunes3 or paciente == lunes4):

                print("Error: el paciente ya tiene turno el lunes.")

            #Buscamos el primer espacio libre
            elif lunes1 == "":
                lunes1 = paciente
                print("Turno reservado: Lunes - Turno 1")

            elif lunes2 == "":
                lunes2 = paciente
                print("Turno reservado: Lunes - Turno 2")

            elif lunes3 == "":
                lunes3 = paciente
                print("Turno reservado: Lunes - Turno 3")

            elif lunes4 == "":
                lunes4 = paciente
                print("Turno reservado: Lunes - Turno 4")

            else:
                print("No hay turnos disponibles para el lunes.")

        #Martes
        elif dia == 2:
            #Verificamos que el paciente no tenga turno
            if (paciente == martes1 or paciente == martes2 or
                paciente == martes3):

                print("Error: el paciente ya tiene turno el martes.")

            #Buscamos el primer espacio libre
            elif martes1 == "":
                martes1 = paciente
                print("Turno reservado: Martes - Turno 1")

            elif martes2 == "":
                martes2 = paciente
                print("Turno reservado: Martes - Turno 2")

            elif martes3 == "":
                martes3 = paciente
                print("Turno reservado: Martes - Turno 3")

            else:
                print("No hay turnos disponibles para el martes.")


    #Opción 2 - Cancelar turno
    elif opcion == 2:

        dia = input("Ingrese día (1=Lunes, 2=Martes): ")

        #Validamos el día
        if not dia.isdigit():
            print("Error: debe ingresar un número.")
            continue

        dia = int(dia)

        if dia < 1 or dia > 2:
            print("Error: día incorrecto.")
            continue

        paciente = input("Nombre del paciente: ")

        #Validamos el nombre
        if not paciente.isalpha():
            print("Error: el nombre debe contener solo letras.")
            continue

        #Lunes
        if dia == 1:
            if paciente == lunes1:
                lunes1 = ""
                print("Turno cancelado.")

            elif paciente == lunes2:
                lunes2 = ""
                print("Turno cancelado.")

            elif paciente == lunes3:
                lunes3 = ""
                print("Turno cancelado.")

            elif paciente == lunes4:
                lunes4 = ""
                print("Turno cancelado.")

            else:
                print("El paciente no tiene turno el lunes.")

        #Martes
        elif dia == 2:
            if paciente == martes1:
                martes1 = ""
                print("Turno cancelado.")

            elif paciente == martes2:
                martes2 = ""
                print("Turno cancelado.")

            elif paciente == martes3:
                martes3 = ""
                print("Turno cancelado.")

            else:
                print("El paciente no tiene turno el martes.")

    #Opción 3 - Ver agenda del día 
    elif opcion == 3:

        dia = input("Ingrese día (1=Lunes, 2=Martes): ")

        #Validamos el día
        if not dia.isdigit():
            print("Error: debe ingresar un número.")
            continue

        dia = int(dia)

        if dia < 1 or dia > 2:
            print("Error: día incorrecto.")
            continue

        #Mostrar lunes
        if dia == 1:

            print("----- LUNES -----")

            if lunes1 == "":
                print("Turno 1: (libre)")
            else:
                print("Turno 1:", lunes1)

            if lunes2 == "":
                print("Turno 2: (libre)")
            else:
                print("Turno 2:", lunes2)

            if lunes3 == "":
                print("Turno 3: (libre)")
            else:
                print("Turno 3:", lunes3)

            if lunes4 == "":
                print("Turno 4: (libre)")
            else:
                print("Turno 4:", lunes4)


        #Mostrar martes
        elif dia == 2:

            print("----- MARTES -----")

            if martes1 == "":
                print("Turno 1: (libre)")
            else:
                print("Turno 1:", martes1)

            if martes2 == "":
                print("Turno 2: (libre)")
            else:
                print("Turno 2:", martes2)

            if martes3 == "":
                print("Turno 3: (libre)")
            else:
                print("Turno 3:", martes3)

    #Opción 4 - Resumen general
    elif opcion == 4:

        #Contadores de turnos ocupados
        ocupados_lunes = 0
        ocupados_martes = 0

        #Contamos los ocupados del lunes
        if lunes1 != "":
            ocupados_lunes += 1

        if lunes2 != "":
            ocupados_lunes += 1

        if lunes3 != "":
            ocupados_lunes += 1

        if lunes4 != "":
            ocupados_lunes += 1

        #Contamos los ocupados del martes
        if martes1 != "":
            ocupados_martes += 1

        if martes2 != "":
            ocupados_martes += 1

        if martes3 != "":
            ocupados_martes += 1


        #Calculamos los disponibles
        disponibles_lunes = 4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        print("----- RESUMEN GENERAL -----")

        print("Lunes:")
        print("Ocupados:", ocupados_lunes)
        print("Disponibles:", disponibles_lunes)

        print("Martes:")
        print("Ocupados:", ocupados_martes)
        print("Disponibles:", disponibles_martes)

        #Comparamos qué día tiene más turnos ocupados
        if ocupados_lunes > ocupados_martes:
            print("Lunes tiene más turnos ocupados.")

        elif ocupados_martes > ocupados_lunes:
            print("Martes tiene más turnos ocupados.")

        else:
            print("Hay empate.")

    #Opción 5 - Salir
    elif opcion == 5:
        print("Sistema cerrado.")
        break

print("EJERCICIO 4 - ESCAPE ROOM: LA BOVEDA")

#Variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

#Controlar cuántas veces seguidas se eligió forzar
forzar_seguidas = 0

#Indicar si el sistema quedó bloqueado
bloqueado = False

#Nombre del agente
agente = input("Ingrese nombre del agente: ")

#El nombre debe contener solo letras
while not agente.isalpha():
    print("Error: ingrese solo letras.")
    agente = input("Ingrese nombre del agente: ")

print("Bienvenido agente", agente)

#Juego principal

#Continúa mientras tenga energía, tiempo, falten cerraduras y no esté bloqueado
while (energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and bloqueado == False):
    print("----- ESTADO -----")
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Código parcial:", codigo_parcial)
    print("Alarma:", alarma)

    print("1) Forzar cerradura")
    print("2) Hackear panel")
    print("3) Descansar")

    opcion = input("Opción: ")

    #Validamos que ingrese un número
    while not opcion.isdigit():
        print("Error: ingrese un número.")
        opcion = input("Opción: ")

    opcion = int(opcion)

    #Validamos que esté entre 1 y 3
    while opcion < 1 or opcion > 3:
        print("Error: opción fuera de rango.")
        opcion = input("Opción: ")

        while not opcion.isdigit():
            print("Error: ingrese un número.")
            opcion = input("Opción: ")

        opcion = int(opcion)

    #Opción 1 - Forzar cerradura
    if opcion == 1:

        #Se cobra el costo
        energia -= 20
        tiempo -= 2

        #Sumamos una vez consecutiva forzando
        forzar_seguidas += 1

        #Si es la tercera vez seguida, se activa alarma y no se abre cerradura
        if forzar_seguidas == 3:
            alarma = True
            print("¡La cerradura se trabó!")
            print("¡Alarma activada!")
            print("No se abrió ninguna cerradura.")

        else:
            #Si la energía está debajo de 40 hay riesgo
            if energia < 40:
                riesgo = input("Ingrese número de riesgo (1-3): ")

                #Validamos que sea número
                while not riesgo.isdigit():
                    print("Error: ingrese un número.")
                    riesgo = input("Ingrese número de riesgo (1-3): ")

                riesgo = int(riesgo)

                #Validamos rango
                while riesgo < 1 or riesgo > 3:
                    print("Error: debe ser entre 1 y 3.")
                    riesgo = input("Ingrese número de riesgo (1-3): ")

                    while not riesgo.isdigit():
                        print("Error: ingrese un número.")
                        riesgo = input("Ingrese número de riesgo (1-3): ")

                    riesgo = int(riesgo)

                #Si elige 3 se activa la alarma
                if riesgo == 3:
                    alarma = True
                    print("¡Alarma activada!")

                #Si no hay alarma, abre cerradura
                else:
                    cerraduras_abiertas += 1
                    print("Cerradura abierta.")

            else:
                #Si hay suficiente energía, abre normalmente
                cerraduras_abiertas += 1
                print("Cerradura abierta.")

    #Opción 2 - Hackear panel
    elif opcion == 2:

        #Se corta la racha de forzar
        forzar_seguidas = 0

        #Costo de hackear
        energia -= 10
        tiempo -= 3

        print("Iniciando hackeo...")

        #El ejercicio pide un for de 4 pasos
        for paso in range(1, 5):

            print("Paso", paso, "de 4")

            #En cada paso agregamos una letra
            codigo_parcial += "A"

            print("Código parcial:", codigo_parcial)

        #Si llega a 4 caracteres abre una cerradura
        if len(codigo_parcial) >= 4 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Hackeo exitoso.")
            print("Se abrió una cerradura.")

    #Opción 3 - Descansar
    elif opcion == 3:

        #Se corta la racha de forzar
        forzar_seguidas = 0

        #Recupera 15 de energía
        energia += 15

        #La energía nunca puede superar 100
        if energia > 100:
            energia = 100

        #Descansar consume 1 de tiempo
        tiempo -= 1

        #Si la alarma está activa pierde 10 extra
        if alarma == True:
            energia -= 10
            print("La alarma consume 10 de energía extra.")

        print("Descanso realizado.")

    #Control de bloqueo
    #Si hay alarma, queda poco tiempo  y todavía no abrió las 3 cerraduras
    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueado = True

#Resultado final
print("----- RESULTADO FINAL -----")

#Si abrió las 3 cerraduras, gana
if cerraduras_abiertas == 3:
    print("VICTORIA")
    print("¡Abriste la bóveda!")

#Si se bloqueó por alarma
elif bloqueado == True:
    print("DERROTA")
    print("El sistema se bloqueó por la alarma.")

#Si se quedó sin energía o tiempo
elif energia <= 0 or tiempo <= 0:
    print("DERROTA")
    print("Te quedaste sin energía o sin tiempo.")


print("EJERCICIO 5 - LA ARENA DEL GLADIADOR")

#Paso 1 - Nombre del gladiador
nombre = input("Ingrese el nombre del Gladiador: ")

#Validamos que el nombre tenga solo letras
while not nombre.isalpha():

    print("Error: Solo se permiten letras.")
    nombre = input("Ingrese el nombre del Gladiador: ")

print("Bienvenido a la arena,", nombre)

#Paso 2 - Estadísticas iniciales

#String
nombre_jugador = nombre

#Int
vida_jugador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado = 15
danio_enemigo = 12

#Boolean
juego_activo = True
turno_gladiador = True

print("=== INICIO DEL COMBATE ===")

#Paso 3 - Ciclo del combate

# El combate continúa mientras ambos tengan vida
while vida_jugador > 0 and vida_enemigo > 0 and juego_activo == True:

    print(nombre_jugador, "(HP:", vida_jugador, ") vs Enemigo (HP:", vida_enemigo, ") | Pociones:", pociones)

    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    opcion = input("Opción: ")

    #Validación del menú
    
    #Validamos que sea un número
    while not opcion.isdigit():
        print("Error: Ingrese un número válido.")
        opcion = input("Opción: ")

    opcion = int(opcion)

    #Validamos que sea 1, 2 o 3
    while opcion < 1 or opcion > 3:

        print("Error: La opción debe ser 1, 2 o 3.")
        opcion = input("Opción: ")

        #Volvemos a validar que sea número
        while not opcion.isdigit():
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")

        opcion = int(opcion)


    #Opción 1 - Ataque pesado

    if opcion == 1:

        #Usamos float para calcular el daño
        danio_final = float(ataque_pesado)

        #Si el enemigo tiene menos de 20, es crítico
        if vida_enemigo < 20:

            danio_final = ataque_pesado * 1.5

            print("¡Golpe Crítico!")

        #Restamos el daño al enemigo
        vida_enemigo -= danio_final

        print("¡Atacaste al enemigo por", danio_final, "puntos de daño!")


    #Opción 2 - Ráfaga veloz

    elif opcion == 2:

        print("¡Inicias una ráfaga de golpes!")

        #Se realizan 3 golpes
        for golpe in range(3):

            #Solo golpeamos si el enemigo sigue vivo
            if vida_enemigo > 0:

                vida_enemigo -= 5

                print("Golpe conectado por 5 de daño")


    #Opción 3 - Curar

    elif opcion == 3:

        #Si quedan pociones, cura 30
        if pociones > 0:

            vida_jugador += 30
            pociones -= 1

            print("Recuperaste 30 puntos de vida.")
            print("Pociones restantes:", pociones)

        #Si no hay pociones, pierde el turno
        else:

            print("¡No quedan pociones!")

    #Turno del enemigo

    #El enemigo ataca solamente si sigue vivo
    if vida_enemigo > 0:

        turno_gladiador = False

        vida_jugador -= danio_enemigo

        print("¡El enemigo te atacó por", danio_enemigo, "puntos de daño!")

        turno_gladiador = True

    #Comprobar si terminó el juego
    if vida_jugador <= 0 or vida_enemigo <= 0:
        juego_activo = False


#Paso 4 - Fin del juego

print("=== FIN DEL COMBATE ===")

#Si el jugador quedó con vida, ganó
if vida_jugador > 0:
    print("¡VICTORIA!", nombre_jugador, "ha ganado la batalla.")

#Si quedó sin vida, perdió
else:
    print("DERROTA. Has caído en combate.")

