"""Verifica que el entorno del proyecto funciona y muestra los recursos de la máquina."""

import platform
import shutil
import sqlite3
import sys


def check_libraries() -> None:
    """Importa cada librería y muestra su versión."""
    libraries = ["pandas", "numpy", "matplotlib", "seaborn", "openpyxl", "psutil"]
    print("=== LIBRERÍAS ===")
    for name in libraries:
        try:
            module = __import__(name)
            print(f"OK  {name:<12} {module.__version__}")
        except ImportError:
            print(f"ERROR  {name} no está instalada")
    print(f"OK  {'sqlite3':<12} {sqlite3.sqlite_version} (incluida en Python)")


def check_hardware() -> None:
    """Muestra CPU, RAM y espacio en disco disponibles."""
    import psutil

    ram = psutil.virtual_memory()
    disk = shutil.disk_usage(".")
    print("\n=== COMPUTADORA ===")
    print(f"Sistema operativo : {platform.system()} {platform.release()}")
    print(f"Núcleos de CPU    : {psutil.cpu_count(logical=False)} físicos / "
          f"{psutil.cpu_count(logical=True)} lógicos")
    print(f"RAM total         : {ram.total / 1e9:.1f} GB")
    print(f"RAM disponible    : {ram.available / 1e9:.1f} GB")
    print(f"Disco libre       : {disk.free / 1e9:.1f} GB")


def check_pandas_and_plot() -> None:
    """Prueba mínima de pandas y matplotlib."""
    import matplotlib
    matplotlib.use("Agg")  # sin ventana: solo comprobamos que funciona
    import matplotlib.pyplot as plt
    import pandas as pd

    df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
    df.plot(x="x", y="y")
    plt.close()
    print("\n=== PRUEBA FUNCIONAL ===")
    print("OK  pandas y matplotlib funcionan correctamente")


if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]}  |  {sys.executable}\n")
    check_libraries()
    check_hardware()
    check_pandas_and_plot()