"""
Nombre del estudiante: Diana Liceth Pérez Mogollón
Grupo: 213022_505
Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
Código Fuente: Autoría propia
"""
#Problema #2: Un restaurante quiere aplicar un 15 % de descuento a algunos productos de su menú.

# Matriz del menú: [nombre, categoría, precio base]
menu = [
    ["Limonada", "Bebida", 7000],
    ["Gaseosa", "Bebida", 4000],
    ["Jugo natural", "Bebida", 8000],
    ["Hamburguesa", "Plato fuerte", 18000],
    ["Empanada", "Entrada", 3000],
    ["Brownie", "Postre", 6000]
]

# Condiciones de la promoción
categoria_objetivo = "Bebida"
umbral = 5000

# Función que calcula el precio final
def calcular_precio_final(categoria,precio):
    # Validar: el precio debe ser mayor que cero
    if precio <=0:
        return None
    if categoria == categoria_objetivo  and precio > umbral:
        return precio * 0.85  # Aplicar descuento del 15%
    return precio  # No aplica descuento

# Mostrar los resultados
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    precio_final = calcular_precio_final(categoria, precio_base)
    if precio_final is None:
        print(f"Error: {nombre}: Precio no válido.")
    else:
        print(f" Producto: {nombre} - Precio Base: ${precio_base} - Precio Final: ${precio_final:.0f}")
