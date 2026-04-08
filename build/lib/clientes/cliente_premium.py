"""
Módulo: cliente_premium.py
Contiene la clase ClientePremium, que hereda de Cliente.
"""

from .cliente import Cliente


class ClientePremium(Cliente):
    """
    Subclase de Cliente con beneficios adicionales.

    Atributos extra:
        descuento (float) -- porcentaje de descuento sobre compras (0-1)
        puntos    (int)   -- puntos acumulados por compras
    """

    PUNTOS_POR_COMPRA = 10  # Atributo de clase

    def __init__(self, nombre: str, email: str, contraseña: str, descuento: float = 0.10):
        super().__init__(nombre, email, contraseña)
        self.descuento = descuento   # p. ej. 0.15 → 15 %
        self.puntos = 0

    def __str__(self) -> str:
        return (
            f"[PREMIUM] Cliente: {self.nombre} | "
            f"Email: {self.email} | "
            f"Descuento: {int(self.descuento * 100)}% | "
            f"Puntos: {self.puntos} | "
            f"Compras realizadas: {len(self.historial)}"
        )


    def agregar_compra(self, producto: str) -> None:
        """
        Extiende el método base: además de registrar la compra,
        acumula puntos automáticamente.
        """
        super().agregar_compra(producto)
        self.acumular_puntos()

    def aplicar_descuento(self, precio: float) -> float:
        """
        Calcula el precio final tras aplicar el descuento del cliente.
        Devuelve el precio con descuento.
        """
        precio_final = precio * (1 - self.descuento)
        ahorro = precio - precio_final
        print(
            f"  Precio original: ${precio:.2f} | "
            f"Descuento {int(self.descuento*100)}%: -${ahorro:.2f} | "
            f"Precio final: ${precio_final:.2f}"
        )
        return precio_final

    def acumular_puntos(self) -> None:
        """Suma los puntos correspondientes a una compra."""
        self.puntos += self.PUNTOS_POR_COMPRA
        print(f" Llevas {self.PUNTOS_POR_COMPRA} puntos. Total: {self.puntos} puntos.")

    def to_dict(self) -> dict:
        """Serializa el cliente premium a diccionario."""
        data = super().to_dict()
        data["tipo"] = "premium"
        data["descuento"] = self.descuento
        data["puntos"] = self.puntos
        return data
