
ventas = [
    {"fecha": "2024-01-01", "producto": "Laptop", "cantidad": 2, "precio": 1200.00},
    {"fecha": "2024-01-01", "producto": "Mouse", "cantidad": 5, "precio": 25.00},
    {"fecha": "2024-01-02", "producto": "Laptop", "cantidad": 1, "precio": 1200.00},
    {"fecha": "2024-01-02", "producto": "Teclado", "cantidad": 3, "precio": 45.00},
    {"fecha": "2024-01-03", "producto": "Mouse", "cantidad": 2, "precio": 25.00}
]

ingresos_totales = 0
for venta in ventas:
    ingresos_totales += (venta["cantidad"] * venta["precio"])

print("total de plata de las ventas: $", ingresos_totales)
print("\nventas cargadas:")
for v in ventas:
    print("fecha:", v["fecha"])
    print("producto:", v["producto"])
    print("cantidad:", v["cantidad"])
    print("precio:", v["precio"])
    print("----------------------")


ventas_por_producto = {}
for venta in ventas:
    producto = venta["producto"]
    cantidad = venta["cantidad"]
    if producto in ventas_por_producto:
        ventas_por_producto[producto] += cantidad
    else:
        ventas_por_producto[producto] = cantidad

producto_mas_vendido = ""
max_cantidad = 0
for producto, cantidad in ventas_por_producto.items():
    if cantidad > max_cantidad:
        max_cantidad = cantidad
        producto_mas_vendido = producto

print("\nproducto que mas salio:", producto_mas_vendido)
print("cantidad vendida:", max_cantidad)


precios_por_producto = {}
for venta in ventas:
    producto = venta["producto"]
    ingreso_venta = venta["cantidad"] * venta["precio"]
    cantidad = venta["cantidad"]
    
    if producto in precios_por_producto:
        
        suma_actual = precios_por_producto[producto][0]
        cantidad_actual = precios_por_producto[producto][1]
        precios_por_producto[producto] = (suma_actual + ingreso_venta, cantidad_actual + cantidad)
    else:
        precios_por_producto[producto] = (ingreso_venta, cantidad)

print("\npromedio por producto:")
for producto, datos in precios_por_producto.items():
    precio_promedio = datos[0] / datos[1]
    print("producto:", producto)
    print("promedio:", precio_promedio)
    print("----------------------")


ingresos_por_dia = {}
for venta in ventas:
    fecha = venta["fecha"]
    ingreso = venta["cantidad"] * venta["precio"]
    if fecha in ingresos_por_dia:
        ingresos_por_dia[fecha] += ingreso
    else:
        ingresos_por_dia[fecha] = ingreso

print("\ningresos por cada dia:")
for fecha, ingreso in ingresos_por_dia.items():
    print("fecha:", fecha)
    print("ingreso:", ingreso)
    print("----------------------")


resumen_ventas = {}
for producto in ventas_por_producto.keys():
    cantidad_total = ventas_por_producto[producto]
    ingresos_totales_producto = precios_por_producto[producto][0]
    precio_promedio_final = ingresos_totales_producto / cantidad_total
    
    resumen_ventas[producto] = {
        "cantidad_total": cantidad_total,
        "ingresos_totales": ingresos_totales_producto,
        "precio_promedio": precio_promedio_final
    }

print("\nresumen final:")
for producto, info in resumen_ventas.items():
    print("producto:", producto)
    print("cantidad total:", info["cantidad_total"])
    print("ingresos totales:", info["ingresos_totales"])
    print("precio promedio:", info["precio_promedio"])
    print("----------------------")


archivo = open("resultados_ventas.txt", "w", encoding="utf-8")
archivo.write("REPORTE DE VENTAS\n")


archivo.write("1) Lista de ventas original\n")
for venta in ventas:
    archivo.write("fecha: " + venta["fecha"] + "\n")
    archivo.write("producto: " + venta["producto"] + "\n")
    archivo.write("cantidad: " + str(venta["cantidad"]) + "\n")
    archivo.write("precio: " + str(venta["precio"]) + "\n")
    archivo.write("----------------------\n")

archivo.write("\n2) Ingresos totales\n")
archivo.write("$" + str(ingresos_totales) + "\n")

archivo.write("\n3) Producto mas vendido\n")
archivo.write(producto_mas_vendido + " - " + str(max_cantidad) + " unidades\n")

archivo.write("\n4) Precio promedio por producto\n")
for producto, datos in precios_por_producto.items():
    promedio = datos[0] / datos[1]
    archivo.write("producto: " + producto + "\n")
    archivo.write("promedio: " + str(promedio) + "\n")
    archivo.write("----------------------\n")

archivo.write("\n5) Ingresos por dia\n")
for fecha, ingreso in ingresos_por_dia.items():
    archivo.write("fecha: " + fecha + "\n")
    archivo.write("ingreso: " + str(ingreso) + "\n")
    archivo.write("----------------------\n")

archivo.write("\n6) Resumen por producto\n")
for producto, info in resumen_ventas.items():
    archivo.write("producto: " + producto + "\n")
    archivo.write("cantidad total: " + str(info["cantidad_total"]) + "\n")
    archivo.write("ingresos totales: " + str(info["ingresos_totales"]) + "\n")
    archivo.write("precio promedio: " + str(info["precio_promedio"]) + "\n")
    archivo.write("----------------------\n")

archivo.close()

print("\narchivo de resultados generado")
