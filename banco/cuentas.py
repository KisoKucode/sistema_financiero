from decimal import Decimal

class Cuenta:
    """Representa una cuenta bancaria con funcionalidades de depósito y retiro."""
    def __init__(self, numero_cuenta, saldo=0):
        """
        Inicializa una nueva instancia de Cuenta.

        Args:
            numero_cuenta (str): El número único de la cuenta.
            saldo (Union[int, float, Decimal]): El saldo inicial de la cuenta.
                                                Se convierte a Decimal para precisión.
        """
        self.numero_cuenta = numero_cuenta
        self.saldo: Decimal = Decimal(str(saldo))

    def depositar(self, monto: Decimal):
        """
        Deposita una cantidad de dinero en la cuenta.

        Args:
            monto (Decimal): La cantidad a depositar. Debe ser un valor positivo.
        """
        if monto > Decimal('0'):
            self.saldo += monto
            print(f"Depósito de ${monto:.2f} realizado. Nuevo saldo: ${self.saldo:.2f}")
        else:
            print("El monto a depositar debe ser positivo.")

    def retirar(self, monto: Decimal):
        """
        Retira una cantidad de dinero de la cuenta.

        Args:
            monto (Decimal): La cantidad a retirar. Debe ser un valor positivo.
        """
        if monto > Decimal('0'):
            if self.saldo >= monto:
                self.saldo -= monto
                print(f"Retiro de ${monto:.2f} realizado. Nuevo saldo: ${self.saldo:.2f}")
            else:
                print("Saldo insuficiente para realizar el retiro.")
        else:
            print("El monto a retirar debe ser positivo.")

    def mostrar_resumen(self):
        """Muestra un resumen del número de cuenta y su saldo actual."""
        print(f"  Cuenta: {self.numero_cuenta} | Saldo: ${self.saldo:.2f}")