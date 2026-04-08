"""
Módulo: cliente.py
Contiene la clase base Cliente para el sistema de compras.
"""


class Cliente:
    """
    Clase que representa a un cliente de la tienda.

    Atributos de clase:
        total_clientes (int): Contador global de clientes registrados.

    Atributos de instancia:
        nombre      -- nombre de usuario único
        email       -- correo electrónico del cliente
        contraseña  -- contraseña de acceso
        historial   -- lista de compras realizadas
    """

    total_clientes = 0  # Atributo de clase

    def __init__(self, nombre: str, email: str, contraseña: str):
        self.nombre = nombre
        self.email = email
        self.contraseña = contraseña
        self.historial: list[str] = []
        Cliente.total_clientes += 1

    # ── Magic methods ──────────────────────────────────────────────────────────

    def __str__(self) -> str:
        return (
            f"Cliente: {self.nombre} | "
            f"Email: {self.email} | "
            f"Compras realizadas: {len(self.historial)}"
        )

    def __repr__(self) -> str:
        return f"Cliente(nombre={self.nombre!r}, email={self.email!r})"

    # ── Métodos de instancia ───────────────────────────────────────────────────

    def agregar_compra(self, producto: str) -> None:
        """Registra un producto en el historial de compras del cliente."""
        self.historial.append(producto)
        print(f"  ✔ '{producto}' agregado al historial de {self.nombre}.")

    def ver_historial(self) -> None:
        """Muestra todas las compras realizadas por el cliente."""
        print(f"\n  Historial de compras de {self.nombre}:")
        if not self.historial:
            print("  (Sin compras registradas)")
            return
        for i, producto in enumerate(self.historial, 1):
            print(f"    {i}. {producto}")

    def verificar_contraseña(self, contraseña: str) -> bool:
        """Devuelve True si la contraseña coincide con la del cliente."""
        return self.contraseña == contraseña

    def to_dict(self) -> dict:
        """Serializa el cliente a un diccionario (para persistencia en archivo)."""
        return {
            "tipo": "cliente",
            "nombre": self.nombre,
            "email": self.email,
            "contraseña": self.contraseña,
            "historial": self.historial,
        }
