import sys
from decimal import Decimal, InvalidOperation # Import Decimal and InvalidOperation for error handling
from clientes import Cliente
from cuentas import Cuenta
from banco import Banco

def mostrar_menu():
    """Muestra el menú principal de opciones de gestión bancaria."""
    print("\n--- Menú de Gestión Bancaria ---")
    print("1. Agregar Cliente")
    print("2. Agregar Cuenta a un Cliente")
    print("3. Realizar Depósito")
    print("4. Realizar Retiro")
    print("5. Mostrar Reporte del Banco")
    print("6. Salir")

def encontrar_cliente(banco: Banco, identificacion: str) -> Cliente | None:
    """
    Busca un cliente en el banco por su identificación.

    Args:
        banco (Banco): El objeto Banco donde buscar.
        identificacion (str): La identificación del cliente a buscar.
    Returns:
        Cliente | None: El objeto Cliente si se encuentra, de lo contrario None.
    """
    for cliente in banco.clientes:
        if cliente.identificacion == identificacion:
            return cliente
    return None

def encontrar_cuenta(cliente: Cliente, numero_cuenta: str) -> Cuenta | None:
    """
    Busca una cuenta específica dentro de las cuentas de un cliente.

    Args:
        cliente (Cliente): El objeto Cliente cuyas cuentas se van a buscar.
        numero_cuenta (str): El número de cuenta a buscar.
    Returns:
        Cuenta | None: El objeto Cuenta si se encuentra, de lo contrario None.
    """
    for cuenta in cliente.cuentas:
        if cuenta.numero_cuenta == numero_cuenta:
            return cuenta
    return None

banco = Banco("Mi Banco")

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == '1':
        nombre = input("Nombre del cliente: ")
        identificacion = input("Identificación del cliente: ")
        cliente = Cliente(nombre, identificacion)
        banco.agregar_cliente(cliente)
        print(f"Cliente {nombre} agregado con éxito.")

    elif opcion == '2':
        identificacion = input("Identificación del cliente: ")
        cliente = encontrar_cliente(banco, identificacion)
        if cliente:
            numero_cuenta = input("Número de la nueva cuenta: ")
            while True:
                try:
                    saldo_inicial_str = input("Saldo inicial de la cuenta: ")
                    saldo_inicial = Decimal(saldo_inicial_str)
                    if saldo_inicial < Decimal('0'):
                        print("El saldo inicial no puede ser negativo. Inténtelo de nuevo.")
                        continue
                    break
                except InvalidOperation:
                    print("Entrada inválida. Por favor, ingrese un número para el saldo inicial.")
            cuenta = Cuenta(numero_cuenta, saldo_inicial) # Pass Decimal
            cliente.agregar_cuenta(cuenta)
            print(f"Cuenta {numero_cuenta} agregada a {cliente.nombre}.")
        else:
            print("Cliente no encontrado.")

    elif opcion == '3':
        identificacion = input("Identificación del cliente: ")
        cliente = encontrar_cliente(banco, identificacion)
        if cliente:
            numero_cuenta = input("Número de cuenta para el depósito: ")
            cuenta = encontrar_cuenta(cliente, numero_cuenta)
            if cuenta:
                while True:
                    try:
                        monto_str = input("Monto a depositar: ")
                        monto = Decimal(monto_str) # Use Decimal
                        break
                    except InvalidOperation:
                        print("Entrada inválida. Por favor, ingrese un número para el monto.")
                cuenta.depositar(monto) # Pass Decimal
            else:
                print("Cuenta no encontrada.")
        else:
            print("Cliente no encontrado.")

    elif opcion == '4':
        identificacion = input("Identificación del cliente: ")
        cliente = encontrar_cliente(banco, identificacion)
        if cliente:
            numero_cuenta = input("Número de cuenta para el retiro: ")
            cuenta = encontrar_cuenta(cliente, numero_cuenta)
            if cuenta:
                while True:
                    try:
                        monto_str = input("Monto a retirar: ")
                        monto = Decimal(monto_str) # Use Decimal
                        break
                    except InvalidOperation:
                        print("Entrada inválida. Por favor, ingrese un número para el monto.")
                cuenta.retirar(monto) # Pass Decimal
            else:
                print("Cuenta no encontrada.")
        else:
            print("Cliente no encontrado.")

    elif opcion == '5':
        banco.generar_reporte_general()

    elif opcion == '6':
        print("Saliendo del sistema. ¡Hasta luego!")
        sys.exit()

    else:
        print("Opción no válida. Inténtelo de nuevo.")
        
        
        
