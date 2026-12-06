# ==============================================================================
# CURSO: Fundamentos de Programación GRUPO (213022_380) - UNAD
# ACTIVIDAD: Fase 5 - Evaluación Final POA (Problema 3: Inventario)
# ==============================================================================


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Calcula la cantidad exacta a pedir para un artículo según su stock.
    - Si stock_actual < stock_minimo -> stock_minimo - stock_actual
    - Si stock_actual >= stock_minimo -> 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reporte_reabastecimiento(inventario):
    """
    Recorre la matriz de inventario y muestra el nombre de cada artículo
    junto con la cantidad exacta a solicitar y su estado.
    """
    print("\n" + "=" * 62)
    print("           REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 62)
    print(f"{'ARTÍCULO':<24} | {'PEDIR':<8} | {'ESTADO'}")
    print("-" * 62)

    total_unidades_pedir = 0
    articulos_a_pedir = 0

    for fila in inventario:
        # Formato de fila: [Código, Nombre, Stock actual, Stock mínimo]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        total_unidades_pedir += cantidad

        if cantidad > 0:
            estado = f"Reabastecer (Stock: {stock_actual}/{stock_minimo})"
            articulos_a_pedir += 1
        else:
            estado = f"Stock suficiente ({stock_actual}/{stock_minimo})"

        print(f"{nombre:<24} | {cantidad:<8} | {estado}")

    print("-" * 62)
    print(f"Artículos que requieren pedido : {articulos_a_pedir}")
    print(f"Total de unidades a solicitar  : {total_unidades_pedir}")
    print("=" * 62 + "\n")


def ver_matriz_completa(inventario):
    """Muestra la matriz completa con todos los campos del Anexo 4."""
    print("\n--- MATRIZ DE INVENTARIO ACTUAL ---")
    print(f"{'CÓDIGO':<10} | {'NOMBRE':<22} | {'ACTUAL':<8} | {'MÍNIMO':<8}")
    print("-" * 56)
    for item in inventario:
        print(f"{item[0]:<10} | {item[1]:<22} | {item[2]:<8} | {item[3]:<8}")
    print()


def agregar_articulo(inventario):
    """Permite agregar un nuevo artículo validando que los stocks sean válidos."""
    print("\n--- AGREGAR NUEVO ARTÍCULO ---")
    codigo = input("Código del artículo: ").strip().upper()
    nombre = input("Nombre del artículo: ").strip()

    if not codigo or not nombre:
        print("Error: El código y el nombre no pueden estar vacíos.\n")
        return

    try:
        stock_actual = int(input("Stock actual (entero >= 0): "))
        stock_minimo = int(input("Stock mínimo requerido (entero >= 0): "))

        if stock_actual < 0 or stock_minimo < 0:
            print("Error: Las cantidades no pueden ser negativas.\n")
            return

        nuevo_registro = [codigo, nombre, stock_actual, stock_minimo]
        inventario.append(nuevo_registro)
        print(f"Artículo '{nombre}' agregado correctamente.\n")

    except ValueError:
        print("Error: Debes ingresar números enteros válidos.\n")


def actualizar_stock(inventario):
    """Permite modificar el stock actual o mínimo de un artículo existente."""
    if not inventario:
        print("El inventario está vacío.\n")
        return

    ver_matriz_completa(inventario)
    codigo_buscado = input("Ingresa el CÓDIGO del artículo a actualizar: ").strip().upper()

    for fila in inventario:
        if fila[0].upper() == codigo_buscado:
            try:
                nuevo_actual = int(input(f"Nuevo stock actual para '{fila[1]}' (actual: {fila[2]}): "))
                nuevo_minimo = int(input(f"Nuevo stock mínimo para '{fila[1]}' (mínimo: {fila[3]}): "))

                if nuevo_actual < 0 or nuevo_minimo < 0:
                    print("Error: Los valores no pueden ser negativos.\n")
                    return

                fila[2] = nuevo_actual
                fila[3] = nuevo_minimo
                print(f"Inventario actualizado para '{fila[1]}'.\n")
                return
            except ValueError:
                print("Error: Ingresa números enteros válidos.\n")
                return

    print("No se encontró ningún artículo con ese código.\n")


def main():
    """Función principal con menú interactivo."""
    # Matriz inicial con 6 artículos (cumple con 'al menos 5 artículos')
    # Formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado Mecánico", 4, 10],
        ["ART-002", "Mouse Óptico", 15, 12],
        ["ART-003", "Monitor 24 Pulgadas", 8, 8],
        ["ART-004", "Cable HDMI", 3, 15],
        ["ART-005", "Memoria USB 64GB", 20, 10],
        ["ART-006", "Base Refrigerante", 2, 7],
    ]

    while True:
        print("==========================================")
        print("   SISTEMA INTERACTIVO DE INVENTARIO UNAD")
        print("==========================================")
        print("1. Generar reporte de reabastecimiento")
        print("2. Ver matriz completa de inventario")
        print("3. Agregar nuevo artículo")
        print("4. Actualizar stock de un artículo")
        print("5. Salir")
        print("==========================================")

        opcion = input("Selecciona una opción (1-5): ").strip()

        if opcion == "1":
            mostrar_reporte_reabastecimiento(inventario)
        elif opcion == "2":
            ver_matriz_completa(inventario)
        elif opcion == "3":
            agregar_articulo(inventario)
        elif opcion == "4":
            actualizar_stock(inventario)
        elif opcion == "5":
            print("\n¡Hasta pronto! Éxitos en tu sustentación de la Fase 5.")
            break
        else:
            print("\nOpción no válida. Por favor elige un número entre 1 y 5.\n")


if __name__ == "__main__":
    main()