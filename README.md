# Análisis del Supermercado

## Objetivo
Integrar los datos de clientes, productos, ventas y detalle_ventas para obtener métricas clave y visualizaciones que ayuden a entender el negocio.

## Metodología
1. Carga de datasets desde `data/`.
2. Limpieza y revisión de tipos de datos.
3. Uniones entre tablas (`ventas + clientes + detalle_ventas + productos`).
4. Cálculo de métricas principales.
5. Visualización y exportación de gráficos a `assets/`.

## Resultados

### Ingresos por ciudad
![Ingresos por ciudad](../assets/ingresos_ciudad.png)

**Hallazgo:** La ciudad con mayores ingresos es **X**, seguida por **Y**. Esto muestra concentración de ventas en ciertas zonas.

---

### Ingresos por categoría
![Ingresos por categoría](../assets/ingresos_categoria.png)

**Hallazgo:** La categoría **X** lidera en ingresos, mientras que **Y** tiene menor participación.

---

### Medios de pago
![Medios de pago](../assets/medios_pago.png)

**Hallazgo:** El medio de pago más utilizado es **X**, lo que indica preferencia de los clientes por este método.

---

### Top categorías por ingresos
![Top categorías por ingresos](../assets/top_categorias_ing.png)

**Hallazgo:** Las categorías más rentables son **X** y **Y**, representando la mayor parte de los ingresos.

---

### Top categorías por cantidad
![Top categorías por cantidad](../assets/top_categorias_qty.png)

**Hallazgo:** Aunque algunas categorías no generan tanto ingreso, sí concentran gran volumen de ventas.

---

## Conclusiones
- La ciudad **X** concentra la mayor parte de los ingresos → oportunidad de reforzar campañas allí.  
- La categoría **X** es la más rentable → conviene mantener stock y promociones.  
- El medio de pago más usado es **X** → importante mantener facilidades en ese canal.  
- Existen categorías con alto volumen pero bajo ingreso → revisar precios o estrategias de venta.  

## Limitaciones
- Los datos corresponden a un período limitado.  
- No se incluyó el nombre de producto en el análisis final, solo categorías.  

## Dependencias
El proyecto usa Python y las siguientes librerías principales: `pandas`, `matplotlib`, `seaborn`, `openpyxl`.
Se incluyó un archivo `requirements.txt` en la raíz con versiones mínimas sugeridas.

## Cómo ejecutar
1. Crea y activa un entorno virtual (opcional pero recomendado).

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Instala dependencias:

```powershell
python -m pip install -r requirements.txt
```

3. Ejecuta el script desde la raíz del proyecto:

```powershell
python .\src\visualizador.py
```

Notas:
- El script espera los archivos Excel en `data/` con los nombres: `clientes.xlsx`, `productos.xlsx`, `ventas.xlsx`, `detalle_ventas.xlsx`.
- El script crea `assets/` automáticamente si no existe.
- El notebook `src/visualizador.ipynb` genera gráficos y los guarda en `../assets/` cuando se ejecuta desde `src/`.

### Recomendaciones
El informe principal del análisis está en este README. La carpeta `docs/` contiene archivos complementarios (pseudocódigo, diagrama, consultas IA).
Añadir tests y un pipeline de comprobación (lint) en próximos sprints.
