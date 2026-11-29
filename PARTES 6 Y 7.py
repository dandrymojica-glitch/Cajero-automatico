# CAMBIAR PIN

def cambiar_pin(posicion):
    print("\nCAMBIAR PIN")

    pin_actual = input("Ingrese su PIN actual: ").strip()

    if not validar_pin(pin_actual) or pin_actual != contraseñas[posicion]:
        print("El PIN actual es incorrecto.")
        return

    while True:
        nuevo_pin = input("Ingrese su nuevo PIN: ").strip()

        if not validar_pin(nuevo_pin):
            print("El PIN debe tener exactamente 4 dígitos.")
            continue

        if nuevo_pin == pin_actual:
            print("El nuevo PIN debe ser diferente al anterior.")
            continue

        confirmar_pin = input("Confirme su nuevo PIN: ").strip()

        if nuevo_pin != confirmar_pin:
            print("Los PIN no coinciden.")
            continue

        contraseñas[posicion] = nuevo_pin
        historiales[posicion].append("CAMBIO DE PIN")

        guardar_datos()

        print("PIN cambiado correctamente.")
        break


# MENÚ DE LA CUENTA

def menu_cuenta(posicion):
    while True:
        print("\nMENÚ DE LA CUENTA")
        print("1 - Consultar balance")
        print("2 - Depositar")
        print("3 - Retirar")
        print("4 - Transferir")
        print("5 - Ver últimas transacciones")
        print("6 - Cambiar PIN")
        print("7 - Cerrar sesión")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            consultar_balance(posicion)

        elif opcion == "2":
            depositar(posicion)

        elif opcion == "3":
            retirar(posicion)

        elif opcion == "4":
            transferir(numeros_cuentas, balances, historiales, posicion)

        elif opcion == "5":
            mostrar_historial(historiales[posicion])

        elif opcion == "6":
            cambiar_pin(posicion)

        elif opcion == "7":
            print("\nSu sesión ha finalizado correctamente.")
            print("Gracias por utilizar nuestro cajero automático.")
            return False

        else:
            print("Opción inválida.")


# PANTALLA DE INICIO

def pantalla_de_inicio():
    print("\nPANTALLA DE INICIO")
    print("1 - Iniciar sesión")
    print("2 - Crear cuenta")
    print("3 - Salir")


# PROGRAMA PRINCIPAL

cargar_datos()

while True:
    pantalla_de_inicio()

    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        posicion = iniciar_sesion(
            numeros_cuentas,
            contraseñas,
            bloqueadas
        )

        if posicion != -1:
            resultado = menu_cuenta(posicion)

            if resultado == False:
                break

    elif opcion == "2":
        crear_cuenta()

    elif opcion == "3":
        print("\nGracias por utilizar nuestro cajero automático.")
        break

    else:
        print("Opción inválida. Seleccione 1, 2 o 3.")
