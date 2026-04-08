Como usar:

### Paso previo importante

Antes que nada, asegúrate de compilar/preparar el proyecto ejecutando:

```bash
pyproject-build.exe
```

# Ejecutar directamente

Para ejecutar el programa directamente desde el código fuente:

```bash
python main.py
```

### Instalar como paquete

Para instalar el paquete en tu entorno Python:

```bash
pip install .
```

Luego, puedes ejecutar el programa con:

```bash
tienda
```
(Recuerda que si sales del programa, tienes que volver al entorno para ejecutar desde el comando #tienda)
## Si aun no tienes el entorno creado (py)

```bash
python -m venv venv
```

# Generar paquete redistribuible

Para crear un paquete redistribuible (wheel y tar.gz):

```bash
python -m pip install build
python -m build
```

Esto genera los archivos en el directorio `dist/`, como `tienda_poo-1.0.0.tar.gz`.
