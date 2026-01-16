#Creacion de Cajero automatico
def cajero_automatico():
    PIN_CORRECTO = "1234"
    intentos = 0
    saldo = 1000  # Saldo inicial
    
    while intentos < 3:
        pin = input("Ingrese su PIN de 4 dígitos: ")
        if pin == PIN_CORRECTO:
            print("\nAcceso concedido. Bienvenido al cajero automático.\n")
            break
        else:
            intentos += 1
            print("PIN incorrecto. Inténtelo de nuevo.")
    else:
        print("\nAcceso bloqueado. Demasiados intentos fallidos.")
        return
    
    while True:
        print("\nMenú de opciones:")
        print("1. Consultar saldo")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            print(f"\nSu saldo actual es: ${saldo}\n")
        elif opcion == "2":
            deposito = float(input("Ingrese la cantidad a depositar: "))
            if deposito > 0:
                saldo += deposito
                print(f"\nDepósito exitoso. Su nuevo saldo es: ${saldo}\n")
            else:
                print("\nCantidad inválida. Inténtelo de nuevo.\n")
        elif opcion == "3":
            retiro = float(input("Ingrese la cantidad a retirar: "))
            if 0 < retiro <= saldo:
                saldo -= retiro
                print(f"\nRetiro exitoso. Su nuevo saldo es: ${saldo}\n")
            else:
                print("\nFondos insuficientes o cantidad inválida.\n")
        elif opcion == "4":
            print("\nGracias por usar el cajero automático. Hasta luego.\n")
            break
        else:
            print("\nOpción no válida. Intente de nuevo.\n")

cajero_automatico()
