from typing import List
from clientes import Cliente # Import Cliente for type hinting

class Banco:
    """Representa un banco que gestiona clientes y sus cuentas."""
    def __init__(self, nombre):
        """
        Inicializa una nueva instancia de Banco.

        Args:
            nombre (str): El nombre del banco.
        """
        self.nombre = nombre
        self.clientes: List[Cliente] = []

    def agregar_cliente(self, cliente: Cliente):
        """
        Agrega un nuevo cliente al banco.

        Args:
            cliente (Cliente): El objeto Cliente a agregar.
        """
        self.clientes.append(cliente)

    def generar_reporte_general(self):
        """Genera y muestra un reporte general de todos los clientes y sus cuentas."""
        print("="*40)
        print(f"Reporte General del Banco: {self.nombre}")
        print("="*40)
        if not self.clientes:
            print("No hay clientes registrados en el banco.")
            return
        for cliente in self.clientes:
            print(f"\nCliente: {cliente.nombre} (ID: {cliente.identificacion})")
            print("-" * 30)
            cliente.mostrar_informacion_cuentas()