"""
setup.py — Configuración del paquete redistribuible.

Para generar el paquete ejecutar:
    python setup.py sdist bdist_wheel

Para instalar localmente:
    pip install .
"""

from setuptools import setup, find_packages

setup(
    name="tienda-clientes-poo",
    version="1.0.0",
    author="Trabajo Práctico - POO",
    description="Sistema de gestión de clientes para una tienda virtual usando POO.",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),          # detecta 'clientes/' automáticamente
    py_modules=["main"],
    python_requires=">=3.10",
    entry_points={
        "console_scripts": [
            "tienda=main:menu",        # comando CLI: $ tienda
        ]
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
