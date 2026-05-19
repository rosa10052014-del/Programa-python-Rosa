# --- Lógica de Negocio (Módulo) ---

def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final aplicando un 15% de descuento si cumple:
    1. La categoría coincide con la categoría objetivo.
    2. El precio base es mayor al umbral definido.
    """
    nombre = producto[0]
    datos = producto[1]
    categoria = datos[0]
    precio_base = datos[1]
    
    # Verificamos las condiciones para el descuento
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
        
    return precio_final

# --- Configuración y Datos ---

# Matriz: [Nombre del Producto, [Categoría, Precio Base]]
menu = [
    ["Hamburguesa Gourmet", ["Plato Fuerte", 25000]],
    ["Pizza Familiar", ["Plato Fuerte", 45000]],
    ["Jugo Natural", ["Bebida", 8000]],
    ["Cerveza Artesanal", ["Bebida", 12000]],
    ["Helado de la Casa", ["Postre", 7000]],
    ["Brownie con Helado", ["Postre", 15000]]
]

# Parámetros de la promoción
CATEGORIA_PROMO = "Plato Fuerte"
UMBRAL = 30000

# --- Salida de Datos ---

print(f"{'PRODUCTO':<25} | {'PRECIO BASE':<15} | {'PRECIO FINAL':<15}")
print("-" * 60)

for producto in menu:
    nombre = producto[0]
    precio_base = producto[1][1]
    
    # Llamada al módulo de cálculo
    precio_final = calcular_precio_final(producto, CATEGORIA_PROMO, UMBRAL)
    
    # Mostramos los resultados con formato de moneda
    print(f"{nombre:<25} | ${precio_base:>13,.0f} | ${precio_final:>13,.0f}")