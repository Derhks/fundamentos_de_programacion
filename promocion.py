"""
Calcula el precio final de los productos de un menú con una promoción del
15 % y muestra un reporte con los precios.
"""
from decimal import Decimal

DESCUENTO = Decimal("0.15")
UMBRAL_PRECIO = Decimal("30000")
CATEGORIA_OBJETIVO = "Platos fuertes"


def calcular_precio_final(
    producto: tuple[str, str, int]
) -> tuple[str, Decimal, Decimal]:
    """
    Calcula el precio final de un producto, con un 15 % de descuento si es de
    la categoría objetivo y su precio base supera el umbral.

    Args:
        producto:
            Una fila de la matriz del menú, con el nombre, la categoría y el
            precio base

    Returns:
        El nombre, el precio base y el precio final redondeado a dos decimales
    """
    nombre, categoria, precio_base_raw = producto
    precio_base = Decimal(precio_base_raw)
    aplica = categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO
    precio_final = (
        round(precio_base * (Decimal("1") - DESCUENTO), 2)
        if aplica
        else round(precio_base, 2)
    )

    return nombre, precio_base, precio_final


def mostrar_reporte(menu: list[tuple[str, str, int]]) -> None:
    """
    Muestra el precio inicial y el precio final de cada producto del menú, y
    cuántos productos recibieron el descuento.

    Args:
        menu:
            La matriz de productos, con una fila por producto
    """
    productos_con_descuento = 0

    for producto in menu:
        nombre, precio_base, precio_final = calcular_precio_final(producto)
        tiene_descuento = precio_final < precio_base
        if tiene_descuento:
            productos_con_descuento += 1
        promo = " (15% desc.)" if tiene_descuento else ""
        print(
            f"{nombre} | Precio inicial: ${precio_base:,.2f} | "
            f"Final: ${precio_final:,.2f}{promo}"
        )

    print(f"Productos con descuento: {productos_con_descuento} de {len(menu)}")


if __name__ == "__main__":
    menu_raw: list[tuple[str, str, int]] = [
        ("Lomito pimienta", "Platos fuertes", 39200),
        ("Pollo hindú", "Platos fuertes", 31900),
        ("Limonada de panela", "Bebidas", 9500),
        ("Jugo de mango 11 Oz", "Bebidas", 8200),
        ("Tiramisú", "Postres", 11700),
        ("Thai pollo", "Platos fuertes", 34300),
        ("Cochinita Pibil", "Platos fuertes", 29600),
        ("Amoretinto 750 ml", "Vinos", 109500),
    ]

    mostrar_reporte(menu_raw)

