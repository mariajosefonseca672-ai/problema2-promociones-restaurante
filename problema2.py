
# Matriz de productos del restaurante

productos = [
    ["Hamburguesa", "Platos principales", 35000],
    ["Pizza familiar", "Platos principales", 45000],
    ["Ensalada César", "Entradas", 22000],
    ["Lasaña", "Platos principales", 32000],
    ["Limonada", "Bebidas", 8000],
    ["Pasta Alfredo", "Platos principales", 28000]
]

# Datos de la promoción
categoria_objetivo = "Platos principales"
umbral = 30000
descuento = 0.15

# Funcion para calcular el precio final

def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los resultados de la promocion

print("======================================")
print("       MENU DEL RESTAURANTE")
print("======================================")

for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("\nProducto:", nombre)
    print("Precio base: $", precio_base)
    print("Precio final: $", int(precio_final))

    if precio_final < precio_base:
        print("Promocion aplicada: 15% de descuento")
    else:
        print("Sin descuento")
        
    print("--------------------------------------")
