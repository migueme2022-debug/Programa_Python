# =====================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 2: Promoción Menú Restaurante
# Estudiante: Miguel Mena
# =====================================================


# MATRIZ DEL MENÚ DEL RESTAURANTE
# Formato:
# [Nombre del producto, Categoría, Precio Base]

menu_restaurante = [
    ["Hamburguesa Especial", "Plato Fuerte", 28000],
    ["Pizza Personal", "Plato Fuerte", 25000],
    ["Jugo Natural", "Bebida", 8000],
    ["Gaseosa", "Bebida", 5000],
    ["Helado de Vainilla", "Postre", 12000],
    ["Pasta Alfredo", "Plato Fuerte", 32000]
]


# VARIABLES DE LA PROMOCIÓN
categoria_objetivo = "Plato Fuerte"
umbral_precio = 20000
descuento = 0.15


# FUNCIÓN PARA CALCULAR EL PRECIO FINAL
def calcular_precio_final(categoria, precio_base):

    # Validar si el producto cumple la promoción
    if categoria == categoria_objetivo and precio_base > umbral_precio:

        # Aplicar descuento del 15%
        precio_final = precio_base - (precio_base * descuento)

    else:
        # Mantener precio normal
        precio_final = precio_base

    return precio_final


# TÍTULO DEL INFORME
print("=" * 55)
print("     INFORME DE PROMOCIÓN DEL RESTAURANTE")
print("=" * 55)


# RECORRER LA MATRIZ CON UN CICLO FOR
for producto in menu_restaurante:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Llamado a la función
    precio_final = calcular_precio_final(
        categoria,
        precio_base
    )

    # MOSTRAR RESULTADOS
    print(f"\nProducto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base:,.0f}")
    print(f"Precio Final: ${precio_final:,.0f}")
    print("-" * 40)
    