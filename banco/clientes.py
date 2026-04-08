from typing import List
from cuentas import Cuenta # Import Cuenta for type hinting

class Cliente:
    """Representa un cliente del banco con sus datos personales y cuentas."""
    def __init__(self, nombre, identificacion):
        """
        Inicializa una nueva instancia de Cliente.

        Args:
            nombre (str): El nombre del cliente.
            identificacion (str): La identificación única del cliente.
        """
        self.nombre = nombre
        self.identificacion = identificacion
        self.cuentas: List[Cuenta] = []

    def agregar_cuenta(self, cuenta: Cuenta):
        """
        Agrega una cuenta a la lista de cuentas del cliente.

        Args:
            cuenta (Cuenta): El objeto Cuenta a agregar.
        """
        self.cuentas.append(cuenta)

    def mostrar_informacion_cuentas(self):
        """Muestra un resumen de todas las cuentas asociadas a este cliente."""
        if not self.cuentas:
            print("  No tiene cuentas asociadas.")
        else:
            for cuenta in self.cuentas:
                cuenta.mostrar_resumen()