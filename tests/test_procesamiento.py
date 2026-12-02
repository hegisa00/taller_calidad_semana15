import sys
from pathlib import Path

import pandas as pd
import pytest

# Permite importar src/ al ejecutar pytest desde la raíz
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.procesamiento import calcular_metricas_ventas


def test_calculo_total_con_datos_conocidos():
    # Arrange: resultado calculado a mano
    # (3*10) + (2*5) + (1*20) = 30 + 10 + 20 = 60
    df = pd.DataFrame({
        "producto": ["A", "B", "C"],
        "cantidad": [3, 2, 1],
        "precio_unitario": [10.0, 5.0, 20.0],
    })

    # Act
    resultado = calcular_metricas_ventas(df)

    # Assert
    assert resultado["total_ventas"] == 60.0
    assert resultado["promedio_venta"] == 20.0
    assert resultado["num_transacciones"] == 3
    assert resultado["producto_mas_vendido"] == "A"


def test_dataframe_vacio_retorna_ceros():
    # Arrange
    df = pd.DataFrame(columns=["producto", "cantidad", "precio_unitario"])

    # Act
    resultado = calcular_metricas_ventas(df)

    # Assert
    assert resultado["total_ventas"] == 0.0
    assert resultado["promedio_venta"] == 0.0
    assert resultado["num_transacciones"] == 0
    assert resultado["producto_mas_vendido"] is None


def test_columnas_faltantes_lanza_error():
    # Test adicional: valida el manejo de errores
    df = pd.DataFrame({"producto": ["A"], "cantidad": [1]})

    with pytest.raises(ValueError):
        calcular_metricas_ventas(df)