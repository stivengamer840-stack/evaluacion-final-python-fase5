# -----------------------------------------------------
# Curso: Fundamentos de Programación
# Nombre del estudiante: Edison Stiven Ávila Cañón
# Grupo: 213022_395
# Programa: Ingeniería de Sistemas
# Fase 5 - Evaluación Final POA
# Problema 2: Gestión de Precios y Promociones en Menú de Restaurante
# Código Fuente: autoría propia
# -----------------------------------------------
# Modulo
def calcular_precio_final(Categoria_producto, Precio_base, Categoria_objetivo, Umbral_precio):
    if Categoria_producto == Categoria_objetivo and Precio_base > Umbral_precio:
        Descuento = Precio_base * 0.15
        return Precio_base - Descuento
    else:
        return Precio_base


def main():
    Menu = [
        ["Pizza", "Comida_rapida", 18000],
        ["Salchipapa", "Comida_rapida", 14000],
        ["Taco", "Comida_rapida", 9000],
        ["limonada", "Bebida_fria", 4000],
        ["Coca_Cola", "Bebida_fria", 5000],
        ["Caffe", "Bebida_caliente", 6000]

    ]

    CATEGORIA_PROMO = "Comida_rapida"
    UMBRAL_PROMO = 11000

    print("=" * 75)
    print(
        f" Reporte de menú - Promo:{CATEGORIA_PROMO} ( mayores a ${UMBRAL_PROMO:,})")
    print("=" * 75)
    print(f"{'Producto':<18} {'Categoría':<15} {'Precio Base':<12} {'Precio Final':<12}")
    print("-" * 75)

    for producto in Menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            categoria, precio_base, CATEGORIA_PROMO, UMBRAL_PROMO)

        print(
            f"{nombre:<18} {categoria:<15} ${precio_base:<12,.2f} ${precio_final:<12,.2f}")
    print("=" * 75)


if __name__ == "__main__":
    main()
