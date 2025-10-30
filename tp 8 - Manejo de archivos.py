#EJERCICIO 1
#with open("productos.txt", "w") as archivo:
#    archivo.write("Lapicera,120.5,30\n")
#    archivo.write("Sacapuntas,30.0,50\n")
#    archivo.write("Carpeta,250.0,40\n")


#EJERCICIO 2
#with open("productos.txt", "r") as archivo:
#    for linea in archivo:
#        datos = linea.strip().split(",")  
#        nombre = datos [0]
#        precio = datos[1]
#        cantidad = datos[2]

#        print(f"Producto: {nombre} | Precio: ${precio} | Cantidad: {cantidad}")


#EJERCICIO 3
#print("Ingresá un nuevo producto.")
#nuevo_nombre = input("Nombre: ")
#nuevo_precio = input("Precio: ")
#nueva_cantidad = input("Cantidad: ")

#with open("productos.txt", "a") as archivo:
#    archivo.write(f"{nuevo_nombre},{nuevo_precio},{nueva_cantidad}\n")

#print("Producto agregado con éxito.")


#EJERCICIO 4
#productos = []

#with open("productos.txt", "r") as archivo:
#    for linea in archivo:
#        datos = linea.strip().split(",")
#        producto = {
#            "nombre": datos[0],
#            "precio": float(datos[1]),
#            "cantidad": int(datos[2])
#        }
#        productos.append(producto)

#print("\nLista de productos:")
#for p in productos:
#    print(f"Producto: {p['nombre']} | Precio: {p['precio']} | Cantidad: {p['cantidad']}")


#EJERCICIO 5
#productos = []

#with open("productos.txt", "r") as archivo:
#    for linea in archivo:
#        datos = linea.strip().split(",")
#        producto = {
#            "nombre": datos[0],
#            "precio": float(datos[1]),
#            "cantidad": int(datos[2])
#        }
#        productos.append(producto)

#buscado = input("\nIngresá el nombre del producto que querés buscar: ")

#encontrado = False
#for p in productos:
#    if p["nombre"].lower() == buscado.lower():  # Lo usamos para comparar sin importar las mayúsculas.
#        print(f"\nProducto encontrado:")
#        print(f"Nombre: {p['nombre']}")
#        print(f"Precio: ${p['precio']}")
#        print(f"Cantidad: {p['cantidad']}")
#        encontrado = True
#        break

#if not encontrado:
#    print("\nError: el producto no existe en la lista.")


#EJERCICIO 6
#productos = [
#    {"nombre": "Lapicera", "precio": 120.5, "cantidad": 30},
#    {"nombre": "Sacapuntas", "precio": 30.0, "cantidad": 50},
#    {"nombre": "Carpeta", "precio": 250.0, "cantidad": 40},
#    {"nombre": "Resaltador", "precio": 180.0, "cantidad": 20}  # Ejemplo que agregué
#]

#with open("productos.txt", "w") as archivo:
#    for p in productos:
#        linea = f"{p['nombre']},{p['precio']},{p['cantidad']}\n"
#        archivo.write(linea)

#print("Archivo actualizado con todos los productos.")

