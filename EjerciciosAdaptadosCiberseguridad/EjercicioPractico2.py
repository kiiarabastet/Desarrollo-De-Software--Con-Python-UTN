PUERTOSSH = 22
puertoIngresado = -1
cantidadPuertosIngresados = 0
historialDeIngresos = []

while puertoIngresado != PUERTOSSH:
    puertoIngresado = int(input("Ingresa el puerto vulnerable (valor entre 0 y 100): "))
    while puertoIngresado < 0 or puertoIngresado > 100:
        print("Error, ingresa un valor entre 0 y 100, volver a intentar")
        puertoIngresado = int(input("Ingresa el puerto vulnerable (valor entre 0 y 100): "))

    cantidadPuertosIngresados +=1
    historialDeIngresos.append(puertoIngresado)

    if puertoIngresado > PUERTOSSH:
        print("El puerto vulnerable está en un número más bajo")
    elif puertoIngresado < PUERTOSSH:
        print("El puerto vulnerable está en un número más alto")
    else:
        print("¡Correcto! EL puerto vulnerable es el 22")

print(f"Tuviste {cantidadPuertosIngresados} intentos")
print(f"Los puertos que ingresaste hasta el momento fueron: {historialDeIngresos}")


#El Registro del Firewall
#Estás configurando el firewall de una red y detectaste que hay un puerto vulnerable por donde se está filtrando información. Tenés que ir probando bloquear distintos puertos hasta dar con el correcto, y el sistema tiene que guardar un registro de todos los puertos que fuiste testeando.

#Reglas del programa:

#El puerto vulnerable (tu valor clave) es el 22 (que suele ser el del protocolo SSH).

#El usuario debe ingresar números de puertos para intentar bloquear.

#Los puertos ingresados solo pueden estar entre el 1 y el 100. (Si pone algo fuera de rango, da error y vuelve a pedir, sin sumar intentos ni guardar nada).

#Si el puerto ingresado es MAYOR a 22, el programa imprime: "El puerto vulnerable está en un número más bajo."

#Si el puerto ingresado es MENOR a 22, el programa imprime: "El puerto vulnerable está en un número más alto."

#Cada intento válido debe guardarse en una lista llamada puertos_testeados usando .append().

#Cada intento válido debe sumar 1 a tu contador de intentos.

#Cuando el usuario ingresa exactamente el 22, el programa termina y muestra:

#1# Un mensaje de éxito con la cantidad de intentos.

#2# El historial completo de la lista con los puertos que se probaron.