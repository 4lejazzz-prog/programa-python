productos_restaurante = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 30000],
    ["Ensalada", "Saludable", 18000],
    ["Jugo Natural", "Bebida", 12000],
    ["Pasta", "Italiana", 28000],
    ["Lasaña", "Italiana", 35000]
]


def calcular_precio_final(categoria, precio):

    categoria_objetivo = "Italiana"
    umbral = 25000

    if categoria == categoria_objetivo and precio > umbral:
        descuento = precio * 0.15
        precio_final = precio - descuento
        mensaje = "Descuento aplicado"

    else:
        precio_final = precio
        mensaje = "Sin descuento"

    return precio_final, mensaje


print("REPORTE DE PROMOCIONES DEL MENU")
print("--------------------------------")


for item in productos_restaurante:

    nombre = item[0]
    categoria = item[1]
    precio = item[2]

    precio_final, mensaje = calcular_precio_final(categoria, precio)

    print("--------------------------------")
    print("Producto:", nombre)
    print("Categoria:", categoria)
    print("Precio base:", precio)
    print("Precio final:", round(precio_final, 2))
    print("Estado:", mensaje)
