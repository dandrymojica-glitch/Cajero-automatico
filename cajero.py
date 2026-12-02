# ===== CONSTANTES =====
MAX_INTENTOS_PIN = 3
LIMITE_RETIRO = 20000
DEPOSITO_MINIMO = 500
DENOMINACIONES = [2000, 1000, 500, 200, 100]

# ===== LISTAS PARALELAS =====
titulares = []
numeros_cuenta = []
pines = []
balances = []
bloqueadas = []
historiales = []

# Funciones de validación y búsqueda

def validar_pin(pin):
    if len(pin) != 4:
        return False

    for caracter in pin:
        if caracter not in "0123456789":
            return False

    return True


def validar_cuenta(cuenta):
    return cuenta.isdigit() and len(cuenta) <= 30


def buscar_cuenta(numeros_cuentas, cuenta):
    for posicion in range(len(numeros_cuentas)):
        if numeros_cuentas[posicion] == cuenta:
            return posicion

    return -1


# Funciones para los montos y billetes

def leer_monto(mensaje):
    try:
        monto = float(input(mensaje))
    except ValueError:
        return 0

    if 0 < monto < float("inf"):
        return monto

    return 0


def desglosar_billetes(monto, denominaciones):
    cantidades = []

    for billete in denominaciones:
        cantidad = monto // billete
        cantidades.append(cantidad)
        monto = monto % billete

    return cantidades

# ===== OPERACIONES =====

def depositar(balances, historiales, i):
    monto = leer_monto("Ingrese el monto a depositar: ")

    if monto <= 0:
        print("El depósito debe ser mayor que cero.")
        return

    balances[i] = balances[i] + monto
    historiales[i].append(f"DEPÓSITO {monto:.2f}")
    print(f"Depósito realizado. Balance: {balances[i]:.2f}")


def retirar(balances, historiales, i):
    monto = leer_monto("Ingrese el monto a retirar: ")

    if monto <= 0 or monto % 100 != 0:
        print("El retiro debe ser un múltiplo positivo de 100.")
        return

    if monto > balances[i]:
        print("Balance insuficiente.")
        return

    if monto > LIMITE_RETIRO:
        print(f"El límite por retiro es {LIMITE_RETIRO}.")
        return

    cantidades = desglosar_billetes(int(monto), DENOMINACIONES)
    balances[i] = balances[i] - monto

    historiales[i].append(f"RETIRO {monto:.2f}")

    print("Retiro realizado. Billetes entregados:")
    for indice in range(len(DENOMINACIONES)):
        print(f"Billetes de {DENOMINACIONES[indice]}: {cantidades[indice]}")

    print(f"Balance restante: {balances[i]:.2f}")


# --- Transferir y historial (Dandris) ---
def transferir(numeros_cuenta, balances, historiales, origen):
    numero_destino = input("Número de cuenta destino: ")
    destino = buscar_cuenta(numeros_cuenta, numero_destino)

    if destino == -1:
        print("La cuenta destino no existe.")
        return
    if destino == origen:
        print("No puedes transferir a tu propia cuenta.")
        return

    monto = leer_monto("Monto a transferir: ")
    if monto > balances[origen]:
        print("Saldo insuficiente.")
        return

    balances[origen] -= monto
    balances[destino] += monto
    historiales[origen].append(f"TRANSFERENCIA ENVIADA {monto:.2f} A {numeros_cuenta[destino]}")
    historiales[destino].append(f"TRANSFERENCIA RECIBIDA {monto:.2f} DE {numeros_cuenta[origen]}")
    print(f"Transferencia de {monto:.2f} realizada con éxito.")

def mostrar_historial(historial, cantidad=5):
    if len(historial) == 0:
        print("No hay transacciones registradas.")
        return
    print(f"--- Últimas {cantidad} transacciones ---")
    for movimiento in historial[-cantidad:]:
        print(movimiento)

# ===== MENÚ DE LA CUENTA =====
def menu_cuenta(i):
    while True:
        print("\n1. Balance  2. Depositar  3. Retirar  4. Transferir")
        print("5. Historial  6. Cambiar PIN  7. Cerrar sesión")
        opcion = input("Opción: ")
        if opcion == "1":
            print(f"Su balance es: {balances[i]:.2f}")
        elif opcion == "2":
            depositar(balances, historiales, i)
        elif opcion == "3":
            retirar(balances, historiales, i)
        elif opcion == "4":
            transferir(numeros_cuenta, balances, historiales, i)
        elif opcion == "5":
            mostrar_historial(historiales[i])
        elif opcion == "6":
            pass  # PENDIENTE
        elif opcion == "7":
            break

# ===== MENÚ PRINCIPAL =====
def pantalla_de_inicio():
    print("**********************")
    print("* Pantalla de inicio *")
    print("**********************")
    print()
    print("1 - Iniciar sesion")
    print("2 - Registrarse")
    print("3 - salir")
    print()


def pantalla_de_depositos():
    print("**************************")
    print("* Menú de Denominaciones *")
    print("**************************")
    print()
    print("1 - 2,000")
    print("2 - 1,000")
    print("3 - 500")
    print("4 - 200")
    print("5 - 100")
    print("0 - salir")


while True:
    pantalla_de_inicio()
    choice = int(input("Seleccione una opcion: "))

    # Para iniciar sesión
    if choice == 1:
        while True:
            cuenta = input("Ingrese su numero de cuenta: ")
            if validar_cuenta(cuenta):
                break

            print("Cuenta invalida")
            print()

        posicion = buscar_cuenta(numeros_cuenta, cuenta)
        if posicion == -1:
            print()
            print("Esa cuenta no está registrada.\n")
            continue

        if bloqueadas[posicion]:
            print("Esta cuenta está bloqueada.")
            continue

        for intento in range(1, MAX_INTENTOS_PIN + 1):
            pin = input("Ingrese su clave: ")

            if pin == pines[posicion]:
                print(f"Bienvenido, {titulares[posicion]}")

                menu_cuenta(posicion)
                break

            print("PIN incorrecto")

            if intento == MAX_INTENTOS_PIN:
                bloqueadas[posicion] = True
                print("Cuenta bloqueada.")

    # Para registrarse
    elif choice == 2:
        nuevo_usuario = input("Ingrese su nombre completo: ")
        numero_de_cuenta = input("Ingrese el numero de cuenta: ")
        nuevo_pin = input("Crea un pin de 4 digitos: ")

        if not validar_cuenta(numero_de_cuenta):
            print("Invalido")
            continue

        if buscar_cuenta(numeros_cuenta, numero_de_cuenta) != -1:
            print("Ese número de cuenta ya está registrado.")
            continue

        if not validar_pin(nuevo_pin):
            print("PIN Invalido")
            continue

        print()
        print("Para completar el registro. Debe de realizar un deposito inicial")
        print("_____________________________________________________________\n")
        print("Presione Enter para continuar")
        input()
        print("Seleccione una de las opciones para hacer el deposito\n")

        deposito_realizado = False
        deposito_inicial = 0

        while True:
            pantalla_de_depositos()
            opcion = int(input("Seleccione una denominación: \n"))
            print()

            if opcion == 1:
                print("Introduzca los billetes en la rendija\n")
                print("Seleccione 'Enter' para indicar 'Listo'")
                input()
                print("Cargando....")
                import time
                time.sleep(5)
                print()
                print("Su deposito fue realiza correctamente\n")
                deposito_inicial = deposito_inicial + 2000
                input("Presione enter para continuar\n")
                presionar1 = int(input("Presione 1 para ir al menu de denominaciones: "))

            elif opcion == 2:
                print("Introduzca los billetes en la rendija\n")
                print("Seleccione 'Enter' para indicar 'Listo'")
                input()
                print("Cargando....")
                import time
                time.sleep(5)
                print()
                print("Su deposito fue realiza correctamente\n")
                deposito_inicial = deposito_inicial + 1000
                input("Presione enter para continuar\n")
                presionar2 = int(input("Presione 1 para ir al menu de denominaciones: "))

            elif opcion == 3:
                print("Introduzca los billetes en la rendija\n")
                print("Seleccione 'Enter' para indicar 'Listo'")
                input()
                print("Cargando....")
                import time
                time.sleep(5)
                print()
                print("Su deposito fue realiza correctamente\n")
                deposito_inicial = deposito_inicial + 500
                input("Presione enter para continuar\n")
                presionar3 = int(input("Presione 1 para ir al menu de denominaciones: "))

            elif opcion == 4:
                print("Introduzca los billetes en la rendija\n")
                print("Seleccione 'Enter' para indicar 'Listo'")
                input()
                print("Cargando....")
                import time
                time.sleep(5)
                print()
                print("Su deposito fue realiza correctamente\n")
                deposito_inicial = deposito_inicial + 200
                input("Presione enter para continuar\n")
                presionar4 = int(input("Presione 1 para ir al menu de denominaciones: "))

            elif opcion == 5:
                print("Introduzca los billetes en la rendija\n")
                print("Seleccione 'Enter' para indicar 'Listo'")
                input()
                print("Cargando....\n")
                import time
                time.sleep(5)
                print()
                print("Su deposito fue realiza correctamente\n")
                deposito_inicial = deposito_inicial + 100
                input("Presione enter para continuar\n")
                presionar5 = int(input("Presione 1 para ir al menu de denominaciones: "))

            elif opcion == 0:
                break

            else:
                print("Opción inválida")
                continue

            deposito_realizado = True

        if deposito_realizado:
            titulares.append(nuevo_usuario)
            numeros_cuenta.append(numero_de_cuenta)
            pines.append(nuevo_pin)
            bloqueadas.append(False)
            balances.append(deposito_inicial)
            historiales.append([f"DEPÓSITO INICIAL {deposito_inicial:.2f}"])
            print("Cuenta registrada correctamente.")

    elif choice == 3:
        break














MARIA LUISA PARTE 6 Y 7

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
