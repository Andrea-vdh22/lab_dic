"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
import pytest

from pedido import Pedido
from producto import Producto


def test_calcular_total_con_varios_productos():
    pedido = Pedido("Ana")
    pedido.agregar_producto(Producto("Lápiz", 1.50))
    pedido.agregar_producto(Producto("Regla", 2.50))

    assert pedido.calcular_total() == pytest.approx(4.00)


def test_mostrar_resumen_incluye_cliente_productos_y_total():
    pedido = Pedido("Luis")
    pedido.agregar_producto(Producto("Libro", 10.00))

    resumen = pedido.mostrar_resumen()
    assert "Luis" in resumen
    assert "Libro" in resumen
    assert "10.00" in resumen


def test_precio_no_positivo_lanza_error():
    with pytest.raises(ValueError):
        Producto("Producto inválido", 0)

    with pytest.raises(ValueError):
        Producto("Producto negativo", -5.0)


def test_lista_productos_inicia_vacia_y_agrega_elementos():
    pedido = Pedido("María")
    assert pedido._productos == []

    prod = Producto("Borrador", 1.00)
    pedido.agregar_producto(prod)
    assert len(pedido._productos) == 1
    assert pedido._productos[0] is prod


if __name__ == "__main__":
    test_calcular_total_con_varios_productos()
    test_mostrar_resumen_incluye_cliente_productos_y_total()
    test_precio_no_positivo_lanza_error()
    test_lista_productos_inicia_vacia_y_agrega_elementos()
    print("Todas las pruebas de pedido pasaron.")
