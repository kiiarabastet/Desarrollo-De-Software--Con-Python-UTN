PIN_SECRETO = 73
pinIngresado = -1
cantIntentos = 0
historialPines = [] #Lista vacía

#Bucle que se repite mientras cantIntentos != (sea distinto a) pinIngresado
while pinIngresado != PIN_SECRETO:
    pinIngresado = int(input("Ingrese el pin secreto (número entre 0 y 99): "))

    #Mientras el número sea < 0 ó > 99 es inválido
    while pinIngresado < 0 or pinIngresado > 99:
        print("¡Error! el pin se encuentra entre el 0 y el 99, vuelva a intentarlo")
        pinIngresado = int(input("Ingrese el pin secreto (número entre 0 y 99): "))

    #Sólo si es válido
    cantIntentos +=1

    #Guardamos en el historial
    historialPines.append(pinIngresado)

    if pinIngresado > PIN_SECRETO:
        print("MAYOR")
    elif pinIngresado < PIN_SECRETO:
        print("MENOR")
    else:
        print("¡CORRECTO!")

#Cuando adivine el pin correcto (PIN_SECRETO)
print(f"Tuviste {cantIntentos} intentos")
print(f"Los pines ingresados fueron: {historialPines}")

#Bloque que se alinea al while (bucle) inicial, al igual que a los print´s de cantIntentos e historialPines
if cantIntentos <= 3:
    print("Nivel de riesgo: CRÍTICO (Muy fácil de vulnerar)")
elif cantIntentos <= 6:
    print("Nivel de riesgo: MEDIO")
elif cantIntentos < 10:
    print("Nivel de riesgo: BAJO")
else:
    print("Nivel de riesgo: SISTEMA ROBUSTO")


#Desafío Práctico: Auditoría de Seguridad 
#Imaginemos que estás realizando una auditoría de seguridad para la infraestructura de una organización. Tu tarea es simular un ataque de fuerza bruta para intentar descifrar el PIN de acceso de un panel de control, y tu programa te va a dar una calificación de riesgo dependiendo de cuántos intentos te tome vulnerarlo.

#Reglas del programa:

#El PIN secreto (tu valor clave) es el 73.

#El auditor (el usuario) debe ingresar números.

#Los valores ingresados solo pueden estar entre el 0 y el 99. (Si ingresa algo fuera de rango, da error y pide de nuevo, sin sumar al contador).

#El programa debe indicar si el PIN secreto es MAYOR o MENOR al número ingresado.

#Cada intento válido debe sumar 1 al contador y guardarse en una lista llamada historial_pines.

#Cuando el auditor ingresa exactamente el 73, el bucle de intentos termina.

#El sistema de calificación final:
#Al terminar, el programa debe mostrar un mensaje final con la cantidad de intentos, la lista completa de pines probados, y usar un bloque if/elif/else para imprimir el nivel de seguridad del panel según esta tabla:

#1# Si se logró vulnerar en 3 intentos o menos: Imprimir "Nivel de Riesgo: CRÍTICO (Muy fácil de vulnerar)"

#2# Si se logró hasta en 6 intentos inclusive: Imprimir "Nivel de Riesgo: MEDIO"

#3# Si se logró en menos de 10 intentos: Imprimir "Nivel de Riesgo: BAJO"

#4# En cualquier otro caso: Imprimir "Nivel de Riesgo: SISTEMA ROBUSTO"