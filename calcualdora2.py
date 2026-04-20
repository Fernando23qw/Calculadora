control = True
while (control):
    match input("¿Qué operación deseas realizar? (suma/resta/multiplicación/división/salir): "):
        case "suma":
            def suma (a, b):
                resultado = a + b
                return resultado    
            numero1 =  int(input("Ingrese el primer número: "))
            numero2 =  int(input("Ingrese el segundo número: "))
            resultado = numero1 + numero2
            print (f"La suma de {numero1} y {numero2} es: {resultado}")
        case "resta":
            def resta (a, b):
                resultado = a - b
                return resultado
            numero1 =  int(input("Ingrese el primer número: "))
            numero2 =  int(input("Ingrese el segundo número: "))
            resultado_resta = numero1 - numero2
            print (f"La resta de {numero1} y {numero2} es: {resultado_resta}")
        case "multiplicación":
            def multiplicacion (a, b):
                resultado = a * b
                return resultado   
            numero1 =  int(input("Ingrese el primer número: "))
            numero2 =  int(input("Ingrese el segundo número: "))
            resultado_multiplicacion = numero1 * numero2
            print (f"La multiplicación de {numero1} y {numero2} es: {resultado_multiplicacion}")
        case "división":
            def division(a, b):
                try:
                    resultado = a / b
                    return resultado
                except ZeroDivisionError:
                    return ("No es válida, no se pude dividir entre 0")
            numero1 =  int(input("Ingrese el primer número: "))
            numero2 =  int(input("Ingrese el segundo número: "))    
            resultado_division = division(numero1, numero2)
            print (f"La división de {numero1} y {numero2} es: {resultado_division}")

        case "salir":
            print("¡Gracias por usar la calculadora! ¡Hasta luego!")

            control = False
        case _: 
            print("Opción no válida. Por favor, elige una operación válida.")

    
