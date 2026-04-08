"""
main.py — Punto de entrada del sistema de gestión de clientes.
Integra el código de la Pre-entrega #1 adaptado a esta segunda entrega.
"""

from clientes import GestorClientes


def menu():
    gestor = GestorClientes()

    while True:
        print("\n" + "=" * 40)
        print("   TIENDA - GESTIÓN DE CLIENTES (POO)")
        print("=" * 40)
        print("  1. Registrar cliente")
        print("  2. Login")
        print("  3. Simular compra")
        print("  4. Ver todos los clientes")
        print("  5. Salir")
        print("-" * 40)
        opcion = input("  Seleccione una opción: ").strip()

        if opcion == "1":
            gestor.registrar()
        elif opcion == "2":
            gestor.login()
        elif opcion == "3":
            gestor.simular_compra()
        elif opcion == "4":
            gestor.mostrar_clientes()
        elif opcion == "5":
            print("\n  ¡Hasta luego!\n")
            break
        else:
            print("  Opción inválida. Intente de nuevo.")


if __name__ == "__main__":
    menu()
