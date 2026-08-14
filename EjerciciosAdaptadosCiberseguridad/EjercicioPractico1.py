TEMPERATURA_IDEAL = 18
temperaturaIngresada = -1
cantidaddeIngresos = 0


while temperaturaIngresada != TEMPERATURA_IDEAL:
    
    #Bucle que se repetirá mientras la temperatura ingresada sea distinta a la temperatura ideal
    
    temperaturaIngresada = int(input("Ingrese la temperatura ideal (entre 0° y 40°): "))

    #(Bucle de lavidación) Mientras la temperatura ingresada sea < 0 ó > 40 será inválido y nos entregará un mensaje de error, vuelva a intentarlo.

    while temperaturaIngresada < 0 or temperaturaIngresada > 40:
        print("Error, vuelva a intentarlo, ingrese un número entre 0 y 40")
        temperaturaIngresada = int(input("Ingrese la temperatura ideal (entre 0° y 40°): "))

    #Si la temperatura ingresada está en el rango de 0° a 40° se puede ejecutar las siguientes líneas de código, significa que el vlaor ingresado es válido

    #Contador de intentos de temperaturas ingresadas hasta dar con la corecta
    cantidaddeIngresos += 1

    #Si la temperatura ingresada (valor) es mayor
    if temperaturaIngresada > TEMPERATURA_IDEAL:
        print("¡Peligro! El servidor sigue muy caliente. Bajá los grados")

    #Si la temperatura ingresada (valor) es menor
    elif temperaturaIngresada < TEMPERATURA_IDEAL:
        print("¡Peligro! Te pasaste de frío. Subí los grados")
    #Si la temperatura ingresada (valor correcto) es la correcta:
    else:
        print(f"¡Perfecto! La temperatura se estabilizará en pocos segundos, te tomó {cantidaddeIngresos} intentos")



    #Tiene que ver con cómo entra el programa al bucle while por primera vez.

#Fijate en la condición principal de tu juego:
#while valorIngresado != VALOR_CLAVE:

#Para que el juego arranque, Python tiene que leer esa línea y decir: "Ah, el valor ingresado es distinto al valor clave, entonces entro al bucle y ejecuto el input".

#¿Qué pasaría si arrancamos con valorIngresado = 0?
#Imaginate que un día decidís que tu VALOR_CLAVE también sea 0 (porque las reglas del juego dicen que el número a adivinar puede ser entre 0 y 100).

#Cuando Python llegue al while, va a evaluar la condición: ¿Es 0 distinto de 0?
#Como la respuesta es No (son iguales), el programa se saltearía el bucle por completo. Iría directo al print final y el juego se terminaría al instante, ¡sin siquiera haberle dado la chance al usuario de escribir algo!

#¿Por qué usamos -1?
#Elegimos -1 (y podríamos haber elegido 101, o 999) porque es un número que sabemos con absoluta seguridad que jamás va a coincidir con el valor clave, ya que el juego solo ocurre entre el 0 y el 100.

#Al inicializar la variable con un valor "imposible" o "fuera de rango" como punto de partida, nos garantizamos al 100% que esa primera comparación siempre va a dar verdadero (-1 != 25), forzando al programa a entrar al while para arrancar el juego.
