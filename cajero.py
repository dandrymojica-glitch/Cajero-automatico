# Autores: Pedro, Dandris y María Luisa

# Datos en común (Pedro y Dandris)
# Listas y datos del cajero

titulares = []
numeros_cuentas = []
contraseñas = []
bloqueadas = []
historiales = []
balances = []

LIMITE_RETIRO = 20000
denominaciones = [2000, 1000, 500, 200, 100]


# Autor: Pedro
# Funciones de validación y búsqueda

def validar_pin(pin):
    if len(pin) != 4:
        return False

    for caracter in pin:
        if caracter not in "0123456789":
            return False

    return True


def validar_cuenta(cuenta):
    return cuenta.isdigit() and len(cuenta) == 10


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


# Autor: Dandris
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
    if monto <= 0:
        print("Ingrese un monto mayor que cero.")
        return
    if monto > balances[origen]:
        print("Saldo insuficiente.")
        return

    balances[origen] -= monto
    balances[destino] += monto
    historiales[origen].append(f"TRANSFERENCIA ENVIADA {monto:.2f} A {numeros_cuenta[destino]}")
    historiales[destino].append(f"TRANSFERENCIA RECIBIDA {monto:.2f} DE {numeros_cuenta[origen]}")
    print(f"\nTransferencia por el monto de RD${monto:.2f} fue realizada con éxito.")
    print("-----------------------------------------------------------------")

def mostrar_historial(historial, cantidad=5):
    if len(historial) == 0:
        print("No hay transacciones registradas.")
        return
    print(f"\n--- Últimas {cantidad} transacciones ---")
    for movimiento in historial[-cantidad:]:
        print(movimiento)

# Autora: María Luisa
def cambiar_pin(posicion):
    print("\n--- CAMBIAR PIN ---")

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

        print("PIN cambiado correctamente.")
        break


# Menú de la cuenta (Pedro, Dandris y María Luisa)
def menu_cuenta(posicion):
    # Menú de la cuenta
    while True:
        print()
        print("----- Menu de la cuenta -----")
        print()
        print("1 - Consultar balance")
        print("2 - Depositar")
        print("3 - Retirar")
        print("4 - Transferir")
        print("5 - Ver últimas transacciones")
        print("6 - Cambiar PIN")
        print("7 - Cerrar sesión")

        opcion_cuenta = input("Seleccione una opción: ")

        if opcion_cuenta == "1":
            print("\n---Consultando Balance---")
            time.sleep(3)
            print(f"Su balance es: RD${balances[posicion]:.2f}")

        elif opcion_cuenta == "2":
            print("\nNo se aceptan billetes de RD$50")
            print()
            monto = leer_monto("Ingrese el monto a depositar: ")
            print("\n---Introduzca los billetes en la rendija---")
            print("\nSeleccione 'Enter' para indicar 'Listo'")
            input()
            if monto > 20000:
                print("\nInvalido. Solo se puede depositar montos menores a 20,000")
                continue

            elif monto <= 0:
                print("El depósito debe ser mayor que cero.")
                continue

            balances[posicion] = balances[posicion] + monto
            historiales[posicion].append(f"DEPÓSITO {monto:.2f}")
            print ("Procesando su deposito...")
            print("__________________________")
            time.sleep(3)
            print("Validando billetes...")
            print("_____________________")
            time.sleep(5)
            print(f"Depósito realizado correctamente. Su Balance es: RD${balances[posicion]:.2f}")

        elif opcion_cuenta == "3":
            monto = leer_monto("Ingrese el monto a retirar: ")

            if monto <= 0 or monto % 100 != 0:
                print("Ingresa un monto mayor que cero que termine en 00, como RD$100, RD$500 o RD$1,200.")
                continue

            if monto > balances[posicion]:
                print("Balance insuficiente.")
                continue

            if monto > LIMITE_RETIRO:
                print(f"El límite por retiro es {LIMITE_RETIRO}.")
                continue

            cantidades = desglosar_billetes(int(monto), denominaciones)
            balances[posicion] = balances[posicion] - monto
            historiales[posicion].append(f"RETIRO {monto:.2f}")

            print("_______________________")
            print("Procesando su retiro...")
            print("_______________________")
            time.sleep(5)
            print("__________________________________________________________________")
            print("Retiro realizado correctamente. Retire los billetes de la rendija.")
            print("__________________________________________________________________")
            print()
            print("Billetes entregados:")
            for indice in range(len(denominaciones)): # Para cada posicion de la lista de denominaciones
                print(f"Billetes de RD${denominaciones[indice]}: {cantidades[indice]}") # Muestra el valor de los billetes y cuantos se entregan
            print()
            print(f"Balance restante: RD${balances[posicion]:.2f}") # muestra el numero con dos decimales

        # Autor: Dandris (transferencia e historial)
        elif opcion_cuenta == "4":
            transferir(numeros_cuentas, balances, historiales, posicion)
        elif opcion_cuenta == "5":
            mostrar_historial(historiales[posicion])

        # Autora: María Luisa (cambio de PIN y cierre de sesión)
        elif opcion_cuenta == "6":
            cambiar_pin(posicion)
        elif opcion_cuenta == "7":
            print("\nSu sesión ha finalizado correctamente.")
            print("Gracias por utilizar nuestro cajero automático.")
            break

        else:
            print("Opción inválida")


# Autor: Pedro (pantallas y programa principal)
def pantalla_de_inicio():
    print()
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
    choice = input("Seleccione una opcion: ").strip()

    if choice not in ("1", "2", "3"):
        print("Opcion invalida. Elige 1, 2 o 3\n")
        continue

    choice = int(choice) # Convierte la opcion a entero despues de validarla

    # Para iniciar sesión
    if choice == 1:
        while True:
            cuenta = input("Ingrese su numero de cuenta: ") # Numero de cuenta es el numero de telefono
            if validar_cuenta(cuenta):
                break

            print("Cuenta invalida")
            print()

        posicion = buscar_cuenta(numeros_cuentas, cuenta)
        if posicion == -1:
            print()
            print("Esa cuenta no está registrada.\n")
            continue

        if bloqueadas[posicion]:
            print("Esta cuenta está bloqueada.")
            continue

        for intento in range(1, 4):
            pin = input("Ingrese su clave: ")

            if pin == contraseñas[posicion]:
                print(f"Bienvenido, {titulares[posicion]}")

                menu_cuenta(posicion)

                break

            print("PIN incorrecto")

            if intento == 3:
                bloqueadas[posicion] = True
                print("Cuenta bloqueada.")

    # Para registrarse
    elif choice == 2:
        nuevo_usuario = input("Ingrese su nombre completo: ")
        if not nuevo_usuario.replace(" ", "").isalpha(): # Si el nombre, al quitarle los espacios, no está formado solo por letras, muestra el print
            print("Nombre Invalido. Escribe solo letras y espacios.\n")
            continue

        numero_de_cuenta = input("Ingrese el numero de cuenta: ")
        if not validar_cuenta(numero_de_cuenta): # Si el numero de cuenta no es valido
            print("Numero de cuenta invalido. Escribe solo digitos.\n")
            continue

        pin_valido = False

        for intento in range(1, 4):
            nuevo_pin = input("Crea un PIN de 4 dígitos: ")

            if validar_pin(nuevo_pin):
                pin_valido = True
                break

            print(f"Escribe exactamente 4 dígitos. Intento {intento} de 3.")

        if not pin_valido:
            print("\nAgotaste los 3 intentos. Volviendo a la pantalla de inicio.")
            print("Cargando...")
            import time
            time.sleep(3)
            continue

        print()
        print("Para completar el registro. Debe de realizar un deposito inicial")
        print("_____________________________________________________________\n")
        print("Presione 'Enter' para continuar")
        input()
        print("Seleccione una de las opciones para hacer el deposito\n")

        deposito_realizado = False
        deposito_inicial = 0

        while True:
            pantalla_de_depositos()
            opcion = input("Seleccione una denominación: ").strip() # Lee la opción y quita los espacios de los extremos». Si escribes solo un espacio, queda un texto vacío.
            print()

            if opcion not in ("0", "1", "2", "3", "4", "5"): # Si lo escrito no está entre las opciones permitidas
                print("Opcion invalida. Elige un numero del 0 al 5\n") # Muestra el aviso y vuele a pedir una opcion ene l menu de denominaciones
                continue

            opcion = int(opcion) # Convierte a entero la opcion ya validada

            if opcion == 1:
                print("---Introduzca los billetes en la rendija---\n")
                print("Seleccione 'Enter' para indicar 'Listo'")
                input()
                print("Cargando....")
                import time
                time.sleep(5)
                print("_________________________________________________")
                print("Su deposito fue realiza correctamente a la cuenta")
                print("_________________________________________________")
                deposito_inicial = deposito_inicial + 2000
                input("Presione 'enter' para continuar")


            elif opcion == 2:
                print("---Introduzca los billetes en la rendija---\n")
                print("Seleccione 'Enter' para indicar 'Listo'")
                input()
                print("Cargando....")
                import time
                time.sleep(5)
                print("_________________________________________________")
                print("Su deposito fue realiza correctamente a la cuenta")
                print("_________________________________________________")
                deposito_inicial = deposito_inicial + 1000
                input("Presione 'enter' para continuar")

            elif opcion == 3:
                print("---Introduzca los billetes en la rendija---\n")
                print("Seleccione 'Enter' para indicar 'Listo'")
                input()
                print("Cargando....")
                import time
                time.sleep(5)
                print("_________________________________________________")
                print("Su deposito fue realiza correctamente a la cuenta")
                print("_________________________________________________")
                deposito_inicial = deposito_inicial + 500
                input("Presione 'enter' para continuar")


            elif opcion == 4:
                print("---Introduzca los billetes en la rendija---\n")
                print("Seleccione 'Enter' para indicar 'Listo'")
                input()
                print("Cargando....")
                import time
                time.sleep(5)
                print("_________________________________________________")
                print("Su deposito fue realiza correctamente a la cuenta")
                print("_________________________________________________")
                deposito_inicial = deposito_inicial + 200
                input("Presione 'enter' para continuar")


            elif opcion == 5:
                print("---Introduzca los billetes en la rendija---\n")
                print("Seleccione 'Enter' para indicar 'Listo'")
                input()
                print("Cargando....\n")
                import time
                time.sleep(5)
                print("_________________________________________________")
                print("Su deposito fue realiza correctamente a la cuenta")
                print("_________________________________________________")
                deposito_inicial = deposito_inicial + 100
                input("Presione 'enter' para continuar")


            elif opcion == 0:
                break

            else:
                print("Opción inválida")
                continue

            deposito_realizado = True
            break

        if deposito_realizado:
            titulares.append(nuevo_usuario)
            numeros_cuentas.append(numero_de_cuenta)
            contraseñas.append(nuevo_pin)
            bloqueadas.append(False)
            balances.append(deposito_inicial)
            historiales.append([f"DEPÓSITO INICIAL {deposito_inicial:.2f}"])
            print("\nCuenta registrada correctamente.")
            posicion = len(numeros_cuentas) - 1
            menu_cuenta(posicion)
            
    elif choice == 3:
        break
