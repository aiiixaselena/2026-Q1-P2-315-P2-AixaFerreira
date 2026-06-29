import json
import csv

def menu():
    print("==============================")
    print("Sistema de Gestión de Supermercado")
    print("==============================")
    print("1. Listar productos")
    print("2. Agregar producto")
    print("3. Buscar producto por nombre")
    print("4. Modificar stock")
    print("5. Eliminar producto")
    print("6. Mostrar productos por categoría")
    print("7. Mostrar estadística")
    print("8. Exportar reporte CSV")
    print("9. Guardar y salir")


    opcion = int(input("Ingrese una opción: "))
    return opcion


def buscar_por_id(lista_productos, id_buscado):
    for producto in lista_productos:
        if producto['id'] == id_buscado:
            return producto
    return None


def mostrar_producto(producto):
    print(f"ID: {producto['id']} | Nombre: {producto['nombre']}")
    
    print(f"Categoria: {producto['categoria']}")
    print(f"Precio: ${producto['precio']}")
    print(f"Stock: {producto['stock']}")


def listar_productos(lista_productos):

    if len(lista_productos) == 0:
        print("No hay productos registrados para mostrar.")
        return

    print("\n--- Listado de Productos ---")
    
    for producto in lista_productos:
        mostrar_producto(producto)
        print("-" * 10)


def agregar_producto(lista_productos):
    print("\n--- Agregar un nuevo Producto ---")

    id_nuevo = len(lista_productos) + 1

    while True:
            nombre = input("Ingrese el nombre del producto: ").strip()
            
            existe = False
            for producto in lista_productos:
                if nombre.lower() == producto['nombre'].lower():
                    existe = True
                    break
            
            if existe:
                print("El producto ya fue registrado. Por favor, intente con otro.")
                print("Volviendo al menú...")
            else:
                break

    categoria = input("Ingrese la categoria del producto:").title()
    precio = int(input("Ingrese el precio del producto: $"))
    stock = int(input("Ingrese el stock del producto: "))

    producto_nuevo = {
        'id': id_nuevo,
        'nombre': nombre,
        'categoria': categoria,
        'precio': precio,
        'stock': stock
    }

    lista_productos.append(producto_nuevo)
    print("¡Producto agregado correctamente!")    


def buscar_por_nombre(lista_productos):
    print("\n--- Búsqueda de Producto (por nombre) ---")

    if len(lista_productos) == 0:
        print("No hay productos registrados para buscar.")
        return

    producto_buscado = input("Indique el nombre del producto que busca: ")

    busqueda = False

    for producto in lista_productos:
        if producto_buscado.lower() == producto['nombre'].lower():
            print("¡Producto encontrado!")
            mostrar_producto(producto)
            busqueda = True
            break
        
    if not busqueda:
        print("Producto no encontrado")
        

def modificar_stock(lista_productos):
    print("\n--- Modificar Stock de un Producto ---")

    if len(lista_productos) == 0:
        print("No hay productos registrados.")
        return

    producto_id = int(input("Indique el ID del producto que quiere modificar: "))
    producto = buscar_por_id(lista_productos, producto_id)

    
    if producto is not None:
            print("\nProducto seleccionado:")
            mostrar_producto(producto)
            
            nuevo_stock = int(input("\nIndique la nueva cantidad en stock: "))
            producto['stock'] = nuevo_stock
            print("Cambio realizado correctamente.")
    else:
            print("Error: El ID ingresado no corresponde a ningún producto.")
            print("Volviendo al menú...")


def eliminar_producto(lista_productos):
    print("\n--- Eliminar Producto ---")

    if len(lista_productos) == 0:
        print("No hay productos registrados.")
        return

    producto_id = int(input("Indique el ID del producto que quiere eliminar: "))
    producto = buscar_por_id(lista_productos, producto_id)
    
    if producto is not None:
        print("\nEl producto seleccionado es:")
        mostrar_producto(producto)
        print("-" * 10)

        lista_productos.remove(producto)

        print("Borrando producto... ")
        print("-" * 10)
        print("Producto eliminado correctamente.")
    else:
        print("Error: El ID ingresado no corresponde a ningún producto.")
        print("Volviendo al menú...")


def mostrar_categorias(lista_productos):
    if len(lista_productos) == 0:
        print("No hay productos registrados para mostrar.")
        return

    productos_categorias = {}

    for producto in lista_productos:
        categoria = producto['categoria'].lower().strip()
        nombre_producto = producto['nombre']

        if categoria in productos_categorias:
            productos_categorias[categoria].append(nombre_producto)
        else:
            productos_categorias[categoria] = [nombre_producto]

    print("\n--- Categorías Registradas ---")
    for cat, nombres in productos_categorias.items():
        print(f"Categoría: {cat.capitalize()}")
        for nombre in nombres:
            print(f"     {nombre}")


def mostrar_estadisticas(lista_productos):
    if len(lista_productos) == 0:
        print("No hay productos registrados para mostrar.")
        return
    
    print("\n--- Reporte de Estadísticas: ---")
    
    total_stock = 0
    suma_precios = 0

    producto_mas_caro = lista_productos[0]
    producto_mas_barato = lista_productos[0]
    cantidad_categorias = {}

    for producto in lista_productos:

        #Calculo el stock total de productos
        total_stock += producto['stock']

        #Calculo el valor total de los productos
        suma_precios += (producto['stock'] * producto['precio'])

        #Busco el producto mas caro
        if producto['precio'] > producto_mas_caro['precio']:
            producto_mas_caro = producto

        #Busco el producto mas barato
        if producto['precio'] < producto_mas_barato['precio']:
            producto_mas_barato = producto

        #Calculo los productos distintos en cada categoria
        categorias = producto['categoria'].lower().strip()
        if categorias in cantidad_categorias:
            cantidad_categorias[categorias] += 1
        else:
            cantidad_categorias[categorias] = 1
    
    #Muestro estadisticas finales:
    print(f"Hay un total de {total_stock} unidades, entre todos los productos del inventario")
    print(f"El costo total de todos los productos en stock es ${suma_precios}")
    print(f"El producto más caro es: {producto_mas_caro['nombre']} a ${producto_mas_caro['precio']}")
    print(f"El producto más barato es: {producto_mas_barato['nombre']} a ${producto_mas_barato['precio']}")
    print(f"Cantidad de productos en cada categoría: ")
    for categoria, cantidad in cantidad_categorias.items():
        print(f"-{categoria.capitalize()}: {cantidad} producto/s")


def exportar_reporte_csv(lista_productos):
    print("\n--- Exportar Reporte a CSV ---")

    if len(lista_productos) == 0:
        print("No hay productos registrados para extraer reporte.")
        return

    nombre_archivo = "reporte_productos.csv"

    with open(nombre_archivo, 'w', newline='', encoding='utf-8') as archivo_csv:
        escritor = csv.writer(archivo_csv, delimiter=';')

        escritores_cabecera = ['ID', 'Nombre', 'Categoría', 'Precio', 'Stock']
        escritor.writerow(escritores_cabecera)

        for producto in lista_productos:
            fila = [
                producto['id'],
                producto['nombre'],
                producto['categoria'],
                producto['precio'],
                producto['stock'],
            ]
            escritor.writerow(fila)

    print(f"¡Reporte exportado con éxito!")
    print(f"Se ha guardado el archivo como: '{nombre_archivo}' en la misma carpeta de tu proyecto.")


def main():
    
    with open('productos.json', 'r', encoding='utf-8') as archivo_json:
        lista_productos = json.load(archivo_json) 

    while True:
        opcion = menu()

        match opcion:
            case 1: listar_productos(lista_productos)
            case 2: agregar_producto(lista_productos)
            case 3: buscar_por_nombre(lista_productos)
            case 4: modificar_stock(lista_productos)
            case 5: eliminar_producto(lista_productos)
            case 6: mostrar_categorias(lista_productos)
            case 7: mostrar_estadisticas(lista_productos)
            case 8: exportar_reporte_csv(lista_productos)
            case 9:
                with open('productos.json', 'w', encoding='utf-8') as archivo_json:
                    json.dump(lista_productos, archivo_json, indent=4, ensure_ascii=False)

                print("Guardando cambios... y saliendo del sistema...")
                break
            case _:
                print("Opción inválida.")


main()