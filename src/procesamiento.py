"""Módulo de procesamiento de datos de ventas."""

import pandas as pd

COLUMNAS_REQUERIDAS = {"producto", "cantidad", "precio_unitario"}


def calcular_metricas_ventas(dataframe: pd.DataFrame) -> dict:
    """Calcula las métricas principales de un conjunto de ventas.

    Para cada registro se calcula el valor de la venta como
    ``cantidad * precio_unitario`` y luego se agregan los resultados.

    Args:
        dataframe (pd.DataFrame): Tabla de ventas con las columnas:
            - ``producto`` (str): nombre del producto vendido.
            - ``cantidad`` (int | float): unidades vendidas.
            - ``precio_unitario`` (int | float): precio por unidad.

    Returns:
        dict: Diccionario con las siguientes llaves:
            - ``total_ventas`` (float): suma de todas las ventas.
            - ``promedio_venta`` (float): valor promedio por transacción.
            - ``num_transacciones`` (int): número de registros procesados.
            - ``producto_mas_vendido`` (str | None): producto con mayor
              cantidad de unidades; ``None`` si no hay registros.

    Raises:
        ValueError: Si el DataFrame no contiene las columnas requeridas.

    Examples:
        >>> df = pd.DataFrame({
        ...     "producto": ["A", "B"],
        ...     "cantidad": [2, 1],
        ...     "precio_unitario": [10.0, 5.0],
        ... })
        >>> calcular_metricas_ventas(df)["total_ventas"]
        25.0
    """
    faltantes = COLUMNAS_REQUERIDAS - set(dataframe.columns)
    if faltantes:
        raise ValueError(f"Faltan columnas requeridas: {sorted(faltantes)}")

    if dataframe.empty:
        return {
            "total_ventas": 0.0,
            "promedio_venta": 0.0,
            "num_transacciones": 0,
            "producto_mas_vendido": None,
        }

    valor_venta = dataframe["cantidad"] * dataframe["precio_unitario"]
    unidades_por_producto = dataframe.groupby("producto")["cantidad"].sum()

    return {
        "total_ventas": float(valor_venta.sum()),
        "promedio_venta": float(valor_venta.mean()),
        "num_transacciones": int(len(dataframe)),
        "producto_mas_vendido": unidades_por_producto.idxmax(),
    }