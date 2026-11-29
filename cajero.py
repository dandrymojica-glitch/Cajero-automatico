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

# ===== AUXILIARES (PENDIENTE: compañeros) =====
def buscar_cuenta(numeros_cuenta, numero):
    pass

def validar_pin(pin):
    pass

def leer_monto(mensaje):
    pass

def desglosar_billetes(monto, denominaciones):
    pass

# ===== OPERACIONES =====
# PENDIENTE: depositar, retirar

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

# ===== SESIÓN (PENDIENTE: compañeros) =====
# iniciar_sesion, crear_cuenta

# ===== MENÚ DE LA CUENTA =====
def menu_cuenta(i):
    while True:
        print("\n1. Balance  2. Depositar  3. Retirar  4. Transferir")
        print("5. Historial  6. Cambiar PIN  7. Cerrar sesión")
        opcion = input("Opción: ")
        if opcion == "1":
            pass  # PENDIENTE
        elif opcion == "2":
            pass  # PENDIENTE
        elif opcion == "3":
            pass  # PENDIENTE
        elif opcion == "4":
            transferir(numeros_cuenta, balances, historiales, i)
        elif opcion == "5":
            mostrar_historial(historiales[i])
        elif opcion == "6":
            pass  # PENDIENTE
        elif opcion == "7":
            break

# ===== MENÚ PRINCIPAL (PENDIENTE: compañeros) =====