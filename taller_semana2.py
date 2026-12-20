
# Taller practico - Semana 2
# Estudiante: Morales Paladines Fabiola Maite
# Programacion Orientada a Objetos

class Producto:

    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    # Metodo para mostrar los datos del producto
    def mostrar_informacion(self):
        print(f"Producto: {self.nombre}")
        print(f"Precio unitario: ${self.precio:.2f}")
        print(f"Cantidad: {self.cantidad}")

    # Metodo para calcular el valor total
    def calcular_total(self):
        return self.precio * self.cantidad


# Creacion de dos objetos
producto1 = Producto("Hamburguesa", 3.50, 2)
producto2 = Producto("Jugo natural", 1.50, 3)

# Mostrar la informacion de los productos
print("=== REGISTRO DE PRODUCTOS ===")

print("\nProducto 1")
producto1.mostrar_informacion()
print(f"Subtotal: ${producto1.calcular_total():.2f}")

print("\nProducto 2")
producto2.mostrar_informacion()
print(f"Subtotal: ${producto2.calcular_total():.2f}")

# Calcular el total del pedido
total = producto1.calcular_total() + producto2.calcular_total()

print(f"\nTotal del pedido: ${total:.2f}")

