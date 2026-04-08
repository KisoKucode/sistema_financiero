##Descripción del Proyecto
Este sistema de gestión bancaria es una aplicación de consola desarrollada en Python. Su objetivo principal es simular las operaciones básicas de un banco, permitiendo gestionar clientes, cuentas bancarias y las transacciones asociadas. El diseño del proyecto se basa en la programación orientada a objetos (POO), lo que garantiza que el código sea modular, escalable y fácil de mantener. Cada componente del sistema (Banco, Cliente y Cuenta) está encapsulado en su propia clase, lo que refleja su comportamiento y responsabilidades únicas.

Estructura del Código
El proyecto está organizado en archivos que encapsulan clases con responsabilidades bien definidas:

main.py: Es el punto de entrada del programa. Contiene el bucle principal que controla el flujo de la aplicación a través de un menú interactivo. También define funciones auxiliares (encontrar_cliente, encontrar_cuenta) para buscar objetos de forma eficiente.

banco.py: Define la clase Banco. Esta es la clase principal que actúa como el agregador central, manteniendo una lista de todos los objetos Cliente del sistema. Su función es gestionar los clientes y generar reportes consolidados.

clientes.py: Define la clase Cliente. Cada objeto Cliente representa a una persona con su propia identificación. Un aspecto clave de esta clase es su relación de agregación con la clase Cuenta, ya que cada cliente puede tener una lista de cuentas asociadas.

cuentas.py: Define la clase Cuenta. Es la clase más granular y se encarga de las operaciones transaccionales. Contiene el saldo de la cuenta y métodos para realizar operaciones fundamentales como depositar y retirar, asegurando que las reglas de negocio (como no permitir retiros si el saldo es insuficiente) se apliquen correctamente.

Flujo de Trabajo y Ejemplos de Uso
Agrega un nuevo cliente:

Selecciona la opción 1.

Ingresa el nombre e identificación del cliente.

El sistema creará un objeto Cliente y lo agregará al Banco.

Crea una cuenta para un cliente:

Selecciona la opción 2.

Usa la identificación del cliente para encontrarlo.

Asigna un número de cuenta y un saldo inicial. El sistema creará un objeto Cuenta y lo asociará al cliente.

Haz un depósito:

Selecciona la opción 3.

Localiza la cuenta por el número de cuenta.

Ingresa el monto a depositar. El saldo de la cuenta se actualizará automáticamente.

Genera un reporte:

Selecciona la opción 5.

El programa recorrerá todos los clientes del banco y mostrará la información de cada una de sus cuentas.