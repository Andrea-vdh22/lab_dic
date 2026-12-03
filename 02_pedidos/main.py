"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
from pedido import Pedido
from producto import Producto


def main():
    producto1 = Producto("Cuaderno cuadriculado", 4.50)
    producto2 = Producto("Set de marcadores", 12.00)

    pedido = Pedido("Andrea Díaz")
    pedido.agregar_producto(producto1)
    pedido.agregar_producto(producto2)

    print(pedido.mostrar_resumen())


if __name__ == "__main__":
    main()