"""
Paquete: clientes
Expone las clases principales para el sistema de gestión de clientes.
"""

from .cliente import Cliente
from .cliente_premium import ClientePremium
from .gestor import GestorClientes

__all__ = ["Cliente", "ClientePremium", "GestorClientes"]
__version__ = "1.0.0"
__author__ = "Trabajo Práctico - POO"
