import logging
from pathlib import Path
import pandas as pd
import sys

logger = logging.getLogger(__name__)


def read_excel_safe(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Archivo no encontrado: {path}")
    try:
        df = pd.read_excel(path)
    except Exception as e:
        raise RuntimeError(f"Error leyendo {path}: {e}")
    return df


def main():
    # Base dir (carpeta raíz del proyecto, dos niveles arriba si este archivo está en src/)
    base_dir = Path(__file__).resolve().parents[1]
    data_dir = base_dir / "data"
    assets_dir = base_dir / "assets"

    # Archivos esperados
    files = {
        "clientes": data_dir / "clientes.xlsx",
        "productos": data_dir / "productos.xlsx",
        "ventas": data_dir / "ventas.xlsx",
        "detalle": data_dir / "detalle_ventas.xlsx",
    }

    # Crear assets si no existe
    assets_dir.mkdir(parents=True, exist_ok=True)

    # Leer archivos con mensajes claros
    try:
        clientes = read_excel_safe(files["clientes"]) 
        productos = read_excel_safe(files["productos"]) 
        ventas = read_excel_safe(files["ventas"]) 
        detalle = read_excel_safe(files["detalle"]) 
    except FileNotFoundError as e:
        logger.error(e)
        sys.exit(2)
    except RuntimeError as e:
        logger.error(e)
        sys.exit(3)

    # Resumen
    print("Cantidad de clientes:", len(clientes))
    print("Cantidad de productos:", len(productos))
    print("Cantidad de ventas:", len(ventas))
    print("Cantidad de registros en detalle de ventas:", len(detalle))

    # Validar columna 'importe'
    if "importe" not in detalle.columns:
        logger.error("La columna 'importe' no está presente en detalle_ventas.xlsx")
        sys.exit(4)

    # Total de ventas (importe)
    try:
        total = detalle["importe"].sum()
    except Exception as e:
        logger.error(f"Error calculando total de importes: {e}")
        sys.exit(5)

    print("Total facturado:", total)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
    main()