# =====================================================
# SISTEMA DE INVENTARIO DE TIENDA DE ARTÍCULOS DE TECNOLOGÍA
# =====================================================
# Diseño:
# - La clase Producto representa dispositivos tecnológicos.
# - La clase Inventario administra los productos.
# - Se usa una lista como estructura de datos principal.
# - Se asume que el código (ID) del producto es único.
# - La búsqueda permite coincidencias parciales.
# =====================================================

class Producto:
    """
    Representa un artículo tecnológico
    Ejemplos: laptops, teclados, celulares, monitores, etc
    """

    def __init__(self, codigo, nombre, cantidad, precio):
        # Código único del producto
        self.codigo = codigo
        # Nombre del dispositivo
        self.nombre = nombre
        # Cantidad disponible en stock
        self.cantidad = cantidad
        # Precio unitario del producto
        self.precio = precio

    def __str__(self):
        # Formato legible para mostrar el producto
        return f"Código:{self.codigo} | {self.nombre} | Stock:{self.cantidad} | Precio:${self.precio:.2f}"


class Inventario:
    """
    Gestiona el inventario de la tienda tecnológica
    Se usa una lista porque el sistema está pensado
    para una tienda pequeña o mediana
    """

    def __init__(self):
        self.productos = []

    def agregar(self, producto):
        """
        Agrega un nuevo producto verificando que
        el código no esté repetido
        """
        if any(p.codigo == producto.codigo for p in self.productos):
            print("❌ Ya existe un producto con ese código")
        else:
            self.productos.append(producto)
            print("✅ Producto agregado al inventario")

    def eliminar(self, codigo):
        """
        Elimina un producto según su código
        """
        self.productos = [p for p in self.productos if p.codigo != codigo]
        print("Producto eliminado (si existía)")

    def actualizar(self, codigo, cantidad=None, precio=None):
        """
        Permite actualizar el stock o el precio
        Se pueden modificar ambos o solo uno
        """
        for p in self.productos:
            if p.codigo == codigo:
                if cantidad is not None:
                    p.cantidad = cantidad
                if precio is not None:
                    p.precio = precio
                print("✅ Producto actualizado")
                return
        print("❌ Producto no encontrado")

    def buscar(self, nombre):
        """
        Busca productos tecnológicos por nombre
        La búsqueda no distingue mayúsculas
        """
        return [p for p in self.productos if nombre.lower() in p.nombre.lower()]

    def mostrar(self):
        """
        Muestra todo el inventario disponible
        """
        if not self.productos:
            print("📦 No hay productos en el inventario.")
        else:
            print("\n🖥 INVENTARIO ACTUAL:")
            for p in self.productos:
                print(p)


# ==========================
# MENÚ INTERACTIVO
# ==========================

inventario = Inventario()

while True:
    print("\n===== TIENDA TECNOLÓGICA =====")
    print("1. Agregar artículo")
    print("2. Eliminar artículo")
    print("3. Actualizar artículo")
    print("4. Buscar artículo")
    print("5. Mostrar inventario")
    print("6. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        codigo = input("Código del producto: ")
        nombre = input("Nombre del artículo: ")
        cantidad = int(input("Cantidad en stock: "))
        precio = float(input("Precio unitario: "))

        inventario.agregar(Producto(codigo, nombre, cantidad, precio))

    elif opcion == "2":
        codigo = input("Código del producto a eliminar: ")
        inventario.eliminar(codigo)

    elif opcion == "3":
        codigo = input("Código del producto a actualizar: ")
        nueva_cantidad = input("Nuevo stock (Enter si no desea cambiar): ")
        nuevo_precio = input("Nuevo precio (Enter si no desea cambiar): ")

        inventario.actualizar(
            codigo,
            int(nueva_cantidad) if nueva_cantidad else None,
            float(nuevo_precio) if nuevo_precio else None
        )

    elif opcion == "4":
        nombre = input("Ingrese nombre del artículo a buscar: ")
        resultados = inventario.buscar(nombre)
        if resultados:
            print("\nResultados encontrados:")
            for p in resultados:
                print(p)
        else:
            print("No se encontraron artículos")

    elif opcion == "5":
        inventario.mostrar()

    elif opcion == "6":
        print("Saliendo del sistema")
        break

    else:
        print("Opción inválida")