"""
Módulo: gestor.py
Gestiona el registro, login y persistencia de clientes en archivo JSON.
"""

import json
import os

from .cliente import Cliente
from .cliente_premium import ClientePremium

ARCHIVO_DATOS = "clientes_data.json"


class GestorClientes:
    """
    Clase encargada de administrar la colección de clientes:
    registro, autenticación, listado y persistencia en disco.
    """

    def __init__(self):
        # Diccionario: nombre → objeto Cliente / ClientePremium
        self._clientes: dict[str, Cliente | ClientePremium] = {}
        self._cargar_desde_archivo()

    # Gestión de clientes

    def registrar(self) -> None:
        """Solicita datos e instancia un nuevo cliente (normal o premium)."""
        print("\n--- REGISTRO DE CLIENTE ---")

        # Nombre
        while True:
            nombre = input("Nombre de usuario: ").strip()
            if not nombre:
                print("  El nombre no puede estar vacío.")
            elif nombre in self._clientes:
                print("  Ese usuario ya existe. Intente con otro.")
            else:
                break

        # Email
        while True:
            email = input("Email: ").strip()
            if "@" not in email or email == "":
                print("  Ingrese un email válido.")
            else:
                break

        # Contraseña
        while True:
            contraseña = input("Contraseña: ").strip()
            if not contraseña:
                print("  La contraseña no puede estar vacía.")
            else:
                break

        # Tipo de cliente
        tipo = input("¿Cliente Premium? (si/no): ").strip().lower()
        if tipo == "si":
            descuento_str = input("Ingrese % de descuento (ej: 15 para 15%): ").strip()
            try:
                descuento = float(descuento_str) / 100
            except ValueError:
                descuento = 0.10
                print("  Valor inválido. Se asignará 10% por defecto.")
            cliente = ClientePremium(nombre, email, contraseña, descuento)
        else:
            cliente = Cliente(nombre, email, contraseña)

        self._clientes[nombre] = cliente
        self._guardar_en_archivo()
        print(f"\n  Bienvenido, {cliente}! Tu cuenta ha sido creada exitosamente.")

    def login(self) -> Cliente | ClientePremium | None:
        """
        Autentica a un cliente. Permite hasta 3 intentos de contraseña.
        Devuelve el objeto Cliente si el login es exitoso, None si falla.
        """
        print("\n--- LOGIN ---")
        nombre = input("Nombre de usuario: ").strip()

        if nombre not in self._clientes:
            print("  Usuario no encontrado. Cuidado pichon")
            return None

        cliente = self._clientes[nombre]
        intentos = 3

        while intentos > 0:
            contraseña = input("Contraseña: ").strip()
            if cliente.verificar_contraseña(contraseña):
                print(f"\n   Login exitoso. ¡Bienvenido, {nombre}!")
                return cliente
            intentos -= 1
            print(f"  Contraseña incorrecta. Intentos restantes: {intentos}")

        print("  Intentos agotados. Acceso bloqueado.")
        return None

    def mostrar_clientes(self) -> None:
        """Lista todos los clientes registrados."""
        print("\n--- CLIENTES REGISTRADOS ---")
        if not self._clientes:
            print("  No hay clientes registrados.")
            return
        print(f"  Total de clientes: {Cliente.total_clientes}\n")
        for cliente in self._clientes.values():
            print(f"  • {cliente}")

    def simular_compra(self) -> None:
        """
        Permite a un cliente logueado agregar una compra a su historial
        y, si es Premium, ver el precio con descuento aplicado.
        """
        cliente = self.login()
        if cliente is None:
            return

        print(f"\n--- SIMULACIÓN DE COMPRA para {cliente.nombre} ---")
        producto = input("Nombre del producto: ").strip()
        if not producto:
            print("  Producto inválido.")
            return

        if isinstance(cliente, ClientePremium):
            precio_str = input("Precio del producto ($): ").strip()
            try:
                precio = float(precio_str)
                cliente.aplicar_descuento(precio)
            except ValueError:
                print("  Precio inválido, se registra sin descuento.")

        cliente.agregar_compra(producto)
        cliente.ver_historial()
        self._guardar_en_archivo()


    def _guardar_en_archivo(self) -> None:
        """Serializa todos los clientes en un archivo JSON."""
        datos = [c.to_dict() for c in self._clientes.values()]
        with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)

    def _cargar_desde_archivo(self) -> None:
        """Carga los clientes desde el archivo JSON (si existe)."""
        if not os.path.exists(ARCHIVO_DATOS):
            return
        try:
            with open(ARCHIVO_DATOS, "r", encoding="utf-8") as f:
                datos = json.load(f)
            for d in datos:
                if d["tipo"] == "premium":
                    c = ClientePremium(d["nombre"], d["email"], d["contraseña"], d["descuento"])
                    c.puntos = d.get("puntos", 0)
                else:
                    c = Cliente(d["nombre"], d["email"], d["contraseña"])
                c.historial = d.get("historial", [])
                self._clientes[c.nombre] = c
            # Ajustar contador de clase
            Cliente.total_clientes = len(self._clientes)
        except (json.JSONDecodeError, KeyError):
            print("  No se pudo cargar el archivo de datos. Iniciando vacío.")
