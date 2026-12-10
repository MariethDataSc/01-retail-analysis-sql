"""Utilidades para cargar y convertir el dataset Online Retail."""

from pathlib import Path

import pandas as pd

# Rutas relativas a la raíz del proyecto (este archivo está en src/)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_XLSX = PROJECT_ROOT / "data" / "raw" / "Online Retail.xlsx"
RAW_CSV = PROJECT_ROOT / "data" / "raw" / "online_retail_raw.csv"


def convert_excel_to_csv() -> None:
    """Lee el Excel original una sola vez y guarda una copia fiel en CSV."""
    if RAW_CSV.exists():
        print(f"El CSV ya existe: {RAW_CSV.name}. No se vuelve a convertir.")
        return

    print("Leyendo el Excel (puede tardar un par de minutos)...")
    df = pd.read_excel(RAW_XLSX, engine="openpyxl")
    df.to_csv(RAW_CSV, index=False)
    print(f"Listo: {len(df):,} filas guardadas en {RAW_CSV.name}")


def load_raw_data() -> pd.DataFrame:
    """Carga los datos crudos desde el CSV (rápido)."""
    return pd.read_csv(
        RAW_CSV,
        parse_dates=["InvoiceDate"],
        dtype={"InvoiceNo": "string", "StockCode": "string"},
    )


if __name__ == "__main__":
    convert_excel_to_csv()