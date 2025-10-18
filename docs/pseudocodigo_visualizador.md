# Pseudocódigo del visualizador

1. Cargar datasets: clientes, productos, ventas, detalle_ventas
2. Revisar y limpiar datos (duplicados, nulos, tipos de datos)
3. Unir tablas:
   - ventas + clientes (id_cliente)
   - ventas + detalle_ventas (id_venta)
   - detalle_ventas + productos (id_producto)
4. Calcular métricas:
   - Ventas totales por ciudad
   - Ventas por categoría de producto
   - Medios de pago más usados
   - Top 10 productos más vendidos
5. Visualizar resultados con gráficos
6. Guardar gráficos en assets/
7. Documentar hallazgos en analisis_supermercado.md
