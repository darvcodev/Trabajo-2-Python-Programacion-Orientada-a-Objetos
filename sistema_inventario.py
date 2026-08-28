"""Sistema básico de inventario desarrollado con programación orientada a objetos."""

from math import isfinite


class Producto:
    """Representa un producto del inventario."""

    def __init__(self, nombre, precio, cantidad):
        """Inicializa un producto validando todos sus datos."""
        self.nombre = self._validar_nombre(nombre)
        self.precio = self._validar_precio(precio)
        self.cantidad = self._validar_cantidad(cantidad)

    @staticmethod
    def _validar_nombre(nombre):
        """Valida y limpia el nombre del producto."""
        if not isinstance(nombre, str):
            raise TypeError("El nombre debe ser una cadena de texto.")

        nombre = nombre.strip()
        if not nombre:
            raise ValueError("El nombre del producto no puede estar vacío.")

        return nombre

    @staticmethod
    def _validar_precio(precio):
        """Valida que el precio sea numérico, finito y no negativo."""
        if isinstance(precio, bool) or not isinstance(precio, (int, float)):
            raise TypeError("El precio debe ser un número.")

        if not isfinite(precio):
            raise ValueError("El precio debe ser un número finito.")

        if precio < 0:
            raise ValueError("El precio debe ser mayor o igual que cero.")

        return float(precio)

    @staticmethod
    def _validar_cantidad(cantidad):
        """Valida que la cantidad sea un entero no negativo."""
        if isinstance(cantidad, bool) or not isinstance(cantidad, int):
            raise TypeError("La cantidad debe ser un número entero.")

        if cantidad < 0:
            raise ValueError("La cantidad debe ser mayor o igual que cero.")

        return cantidad

    def actualizar_precio(self, nuevo_precio):
        """Actualiza el precio del producto después de validarlo."""
        self.precio = self._validar_precio(nuevo_precio)

    def actualizar_cantidad(self, nueva_cantidad):
        """Actualiza la cantidad del producto después de validarla."""
        self.cantidad = self._validar_cantidad(nueva_cantidad)

    def calcular_valor_total(self):
        """Devuelve el valor total del producto en el inventario."""
        return self.precio * self.cantidad

    def __str__(self):
        """Devuelve una representación legible del producto."""
        return (
            f"{self.nombre} | Precio: ${self.precio:.2f} | "
            f"Cantidad: {self.cantidad} | "
            f"Valor total: ${self.calcular_valor_total():.2f}"
        )


class Inventario:
    """Gestiona una colección de productos."""

    def __init__(self):
        """Inicializa un inventario vacío."""
        self.productos = []

    def agregar_producto(self, producto):
        """Agrega un objeto Producto al inventario."""
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar objetos de tipo Producto.")

        self.productos.append(producto)

    def buscar_producto(self, nombre):
        """Busca un producto por nombre, ignorando mayúsculas y minúsculas."""
        if not isinstance(nombre, str):
            raise TypeError("El nombre de búsqueda debe ser una cadena de texto.")

        nombre = nombre.strip()
        if not nombre:
            raise ValueError("El nombre de búsqueda no puede estar vacío.")

        nombre_busqueda = nombre.casefold()
        for producto in self.productos:
            if producto.nombre.casefold() == nombre_busqueda:
                return producto

        return None

    def calcular_valor_inventario(self):
        """Devuelve la suma del valor total de todos los productos."""
        return sum(producto.calcular_valor_total() for producto in self.productos)

    def listar_productos(self):
        """Muestra todos los productos almacenados."""
        if not self.productos:
            print("\nEl inventario está vacío.")
            return

        print("\n=== Productos del inventario ===")
        for indice, producto in enumerate(self.productos, start=1):
            print(f"{indice}. {producto}")


def _leer_precio():
    """Solicita un precio y lo convierte a float."""
    entrada = input("Precio del producto: ").strip().replace(",", ".")
    return float(entrada)


def _leer_cantidad():
    """Solicita una cantidad y la convierte a int."""
    entrada = input("Cantidad disponible: ").strip()
    return int(entrada)


def _agregar_producto_desde_menu(inventario):
    """Solicita los datos y agrega un producto al inventario."""
    nombre = input("Nombre del producto: ")
    precio = _leer_precio()
    cantidad = _leer_cantidad()

    producto = Producto(nombre, precio, cantidad)
    inventario.agregar_producto(producto)
    print("Producto agregado correctamente.")


def _buscar_producto_desde_menu(inventario):
    """Busca y muestra un producto solicitado por el usuario."""
    nombre = input("Nombre del producto que desea buscar: ")
    producto = inventario.buscar_producto(nombre)

    if producto is None:
        print("Producto no encontrado.")
    else:
        print(f"Producto encontrado: {producto}")


def menu_principal(inventario):
    """Muestra el menú y procesa opciones hasta que el usuario salga."""
    while True:
        print("\n=== Sistema de inventario ===")
        print("1. Agregar producto")
        print("2. Buscar producto")
        print("3. Listar productos")
        print("4. Calcular valor total del inventario")
        print("5. Salir")

        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                _agregar_producto_desde_menu(inventario)
            elif opcion == "2":
                _buscar_producto_desde_menu(inventario)
            elif opcion == "3":
                inventario.listar_productos()
            elif opcion == "4":
                valor_total = inventario.calcular_valor_inventario()
                print(f"Valor total del inventario: ${valor_total:.2f}")
            elif opcion == "5":
                print("\nGracias por utilizar el sistema de inventario. ¡Hasta luego!")
                break
            else:
                print("Opción no válida. Seleccione un número del 1 al 5.")
        except (TypeError, ValueError) as error:
            print(f"Error: {error}")


def main():
    """Crea el inventario e inicia la aplicación."""
    inventario = Inventario()

    try:
        menu_principal(inventario)
    except (EOFError, KeyboardInterrupt):
        print("\nEntrada finalizada.")
        print("¡Hasta luego!")


if __name__ == "__main__":
    main()
