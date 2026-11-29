
import json
import os
import math

# CONSTANTES Y LISTAS

ARCHIVO_DATOS = "cajero_datos.json"

MAX_INTENTOS_PIN = 3
DEPOSITO_MINIMO = 500
DENOMINACIONES = [2000, 1000, 500, 200, 100]

titulares = []
numeros_cuentas = []
contraseñas = []
bloqueadas = []
historiales = []
balances = []


# GUARDAR Y CARGAR LOS DATOS

def guardar_datos():
    datos = {
        "titulares": titulares,
        "numeros_cuentas": numeros_cuentas,
        "contraseñas": contraseñas,
        "bloqueadas": bloqueadas,
        "historiales": historiales,
        "balances": balances
    }

    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)


def cargar_datos():
    if not os.path.exists(ARCHIVO_DATOS):
        return

    try:
        with open(ARCHIVO_DATOS, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        titulares.extend(datos["titulares"])
        numeros_cuentas.extend(datos["numeros_cuentas"])
        contraseñas.extend(datos["contraseñas"])
        bloqueadas.extend(datos["bloqueadas"])
        historiales.extend(datos["historiales"])
        balances.extend(datos["balances"])

    except (json.JSONDecodeError, KeyError, TypeError):
        print("No se pudieron cargar los datos guardados.")


# FUNCIONES DE VALIDACIÓN Y BÚSQUEDA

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


# FUNCIONES PARA LOS MONTOS Y BILLETES

def leer_monto(mensaje):
    try:
        monto = float(input(mensaje))
    except ValueError:
        print("Ingrese un monto válido.")
        return 0

    if math.isfinite(monto) and monto > 0:
        return monto

    print("El monto debe ser mayor que cero.")
    return 0


def desglosar_billetes(monto, denominaciones):
    cantidades = []

    for billete in denominaciones:
        cantidad = monto // billete
        cantidades.append(int(cantidad))
        monto = monto % billete

    return cantidades


# CREAR CUENTA

def crear_cuenta():
    print("\nCREAR CUENTA")

    nombre = input("Nombre completo del titular: ").strip()

    if nombre == "":
        print("Debe ingresar el nombre del titular.")
        return

    numero = input("Número de cuenta: ").strip()

    if not validar_cuenta(numero):
        print("Número de cuenta inválido.")
        return

    if buscar_cuenta(numeros_cuentas, numero) != -1:
        print("Ese número de cuenta ya existe.")
        return

    pin = input("Cree un PIN de 4 dígitos: ").strip()

    if not validar_pin(pin):
        print("El PIN debe tener exactamente 4 dígitos.")
        return

    print(f"\nEl depósito inicial mínimo es de RD${DEPOSITO_MINIMO:.2f}.")

    while True:
        deposito = leer_monto("Ingrese el depósito inicial: ")

        if deposito >= DEPOSITO_MINIMO:
            break

        print("El depósito no alcanza el mínimo requerido.")

    titulares.append(nombre)
    numeros_cuentas.append(numero)
    contraseñas.append(pin)
    bloqueadas.append(False)
    balances.append(deposito)
    historiales.append([f"DEPÓSITO INICIAL: RD${deposito:.2f}"])

    guardar_datos()

    print("\nCuenta creada correctamente.")
    print(f"Titular: {nombre}")
    print(f"Número de cuenta: {numero}")
    print(f"Balance inicial: RD${deposito:.2f}")


# INICIAR SESIÓN

def iniciar_sesion(numeros_cuentas, contraseñas, bloqueadas):
    print("\nINICIAR SESIÓN")

    cuenta = input("Ingrese su número de cuenta: ").strip()

    if not validar_cuenta(cuenta):
        print("Número de cuenta inválido.")
        return -1

    posicion = buscar_cuenta(numeros_cuentas, cuenta)

    if posicion == -1:
        print("La cuenta no está registrada.")
        return -1

    if bloqueadas[posicion]:
        print("Esta cuenta está bloqueada.")
        return -1

    for intento in range(1, MAX_INTENTOS_PIN + 1):
        pin = input("Ingrese su PIN: ").strip()

        if pin == contraseñas[posicion]:
            print(f"\nBienvenido, {titulares[posicion]}")
            return posicion

        print("PIN incorrecto.")

        if intento == MAX_INTENTOS_PIN:
            bloqueadas[posicion] = True
            guardar_datos()
            print("Cuenta bloqueada después de tres intentos.")

    return -1


# CONSULTAR BALANCE

def consultar_balance(posicion):
    print(f"\nSu balance actual es: RD${balances[posicion]:.2f}")


# DEPOSITAR

def depositar(posicion):
    monto = leer_monto("Ingrese el monto a depositar: ")

    if monto <= 0:
        return

    balances[posicion] += monto
    historiales[posicion].append(f"DEPÓSITO: RD${monto:.2f}")

    guardar_datos()

    print("Depósito realizado correctamente.")
    consultar_balance(posicion)


# RETIRAR

def retirar(posicion):
    monto = leer_monto("Ingrese el monto a retirar: ")

    if monto <= 0:
        return

    if monto % 100 != 0:
        print("El retiro debe ser múltiplo de 100.")
        return

    if monto > balances[posicion]:
        print("Balance insuficiente.")
        return

    cantidades = desglosar_billetes(int(monto), DENOMINACIONES)

    balances[posicion] -= monto
    historiales[posicion].append(f"RETIRO: RD${monto:.2f}")

    guardar_datos()

    print("\nRetiro realizado correctamente.")
    print("Billetes entregados:")

    for indice in range(len(DENOMINACIONES)):
        print(
            f"Billetes de RD${DENOMINACIONES[indice]}: "
            f"{cantidades[indice]}"
        )

    consultar_balance(posicion)


# TRANSFERIR

def transferir(numeros_cuentas, balances, historiales, origen):
    numero_destino = input("Número de cuenta destino: ").strip()

    destino = buscar_cuenta(numeros_cuentas, numero_destino)

    if destino == -1:
        print("La cuenta destino no existe.")
        return

    if destino == origen:
        print("No puede transferir a su propia cuenta.")
        return

    if bloqueadas[destino]:
        print("La cuenta destino está bloqueada.")
        return

    monto = leer_monto("Monto a transferir: ")

    if monto <= 0:
        return

    if monto > balances[origen]:
        print("Saldo insuficiente.")
        return

    balances[origen] -= monto
    balances[destino] += monto

    historiales[origen].append(
        f"TRANSFERENCIA ENVIADA: RD${monto:.2f} "
        f"A {numeros_cuentas[destino]}"
    )

    historiales[destino].append(
        f"TRANSFERENCIA RECIBIDA: RD${monto:.2f} "
        f"DE {numeros_cuentas[origen]}"
    )

    guardar_datos()

    print("Transferencia realizada correctamente.")
    consultar_balance(origen)


# MOSTRAR HISTORIAL

def mostrar_historial(historial, cantidad=5):
    print(f"\nÚLTIMAS {cantidad} TRANSACCIONES")

    if len(historial) == 0:
        print("No hay transacciones registradas.")
        return

    for movimiento in historial[-cantidad:]:
        print(movimiento)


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
