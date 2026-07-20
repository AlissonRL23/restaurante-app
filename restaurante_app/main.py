from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def mostrar_menu() -> None:
    print("========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")

def ejecutar_sistema() -> None:
    # Instanciamos el servicio del restaurante encargado de la persistencia en memoria
    restaurante_servicio = Restaurante()
    
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            print("\n--- REGISTRAR PRODUCTO ---")
            codigo = input("Código del producto: ").strip()
            nombre = input("Nombre: ").strip()
            categoria = input("Categoría (ej. Platos Fuertes, Entradas): ").strip()
            try:
                precio = float(input("Precio: ").strip())
            except ValueError:
                print(">> Error: El precio debe ser un número válido.")
                continue
                
            nuevo_producto = Producto(codigo, nombre, categoria, precio)
            if restaurante_servicio.registrar_producto(nuevo_producto):
                print(">> ¡Producto registrado con éxito!")
            else:
                print(">> Error: Ya existe un producto con el código ingresado.")
                
        elif opcion == "2":
            print("\n--- REGISTRAR BEBIDA ---")
            codigo = input("Código de la bebida: ").strip()
            nombre = input("Nombre: ").strip()
            categoria = input("Categoría (ej. Bebidas Alcohólicas, Jugos): ").strip()
            try:
                precio = float(input("Precio: ").strip())
            except ValueError:
                print(">> Error: El precio debe ser un número válido.")
                continue
            tamano = input("Tamaño (ej. 500ml, Familiar): ").strip()
            envase = input("Tipo de envase (ej. Vidrio, Lata): ").strip()
            
            # Gracias a LSP, pasamos Bebida como si fuera un Producto al mismo servicio
            nueva_bebida = Bebida(codigo, nombre, categoria, precio, tamano, envase)
            if restaurante_servicio.registrar_producto(nueva_bebida):
                print(">> ¡Bebida registrada con éxito!")
            else:
                print(">> Error: Ya existe un producto o bebida con el código ingresado.")
                
        elif opcion == "3":
            print("\n--- REGISTRAR CLIENTE ---")
            identificacion = input("Identificación / Cédula: ").strip()
            nombre = input("Nombre completo: ").strip()
            correo = input("Correo electrónico: ").strip()
            
            nuevo_cliente = Cliente(identificacion, nombre, correo)
            if restaurante_servicio.registrar_cliente(nuevo_cliente):
                print(">> ¡Cliente registrado con éxito!")
            else:
                print(">> Error: Ya existe un cliente con esta identificación.")
                
        elif opcion == "4":
            print("\n--- LISTA DE PRODUCTOS Y BEBIDAS ---")
            productos = restaurante_servicio.listar_productos()
            if not productos:
                print("No hay productos registrados en el sistema.")
            else:
                # Aquí se evidencia el POLIMORFISMO puro sin condicionales de tipo isinstance()
                for prod in productos:
                    print(prod.mostrar_informacion())
                    
        elif opcion == "5":
            print("\n--- LISTA DE CLIENTES REGISTRADOS ---")
            clientes = restaurante_servicio.listar_clientes()
            if not clientes:
                print("No hay clientes registrados en el sistema.")
            else:
                for cli in clientes:
                    print(cli.mostrar_informacion())
                    
        elif opcion == "6":
            print("\nSaliendo del sistema... ¡Buen provecho!")
            break
        else:
            print(">> Opción no válida. Por favor, intente de nuevo.")
        print()

if __name__ == "__main__":
    ejecutar_sistema()
