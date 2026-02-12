
#desaempaquetado de arreglos

datos =[1,2,3,4,5]
print(f"Lista original: {datos}")
copia_datos= datos = datos
print(f"lista 2:{copia_datos}")
copia_datos = datos.append(6)
#forma adecuada de  HACER UNA COPIADE UN A LISTA DESEMPAQUETADA
copia_datos =[*datos]

# for i in datos:
#     copia_datos.append(i)

#impresion de una lista con desempaquetado
copia_datos=[*datos]

print(f" lista original  ID: {id(datos)}, contenido: {datos}")
print(f" lista 2 ID: {id(copia_datos)},contenido {copia_datos}")



def impresion_nombres(*nombres):
    print("Los nombres son:", *nombres)


# Llamada correcta a la función
impresion_nombres("Yedani", "Daniela", "Juan")


def impresion_datos(**data):
    print("Los datos son:", data)



impresion_datos(nombre="Yedani", tel=5654974611, carrera="Sistemas")


diccionario_datos = {
    "marca": "Ford",
    "modelo": "Mustang"
}

copia_diccionario = {**diccionario_datos}

impresion_datos(**copia_diccionario)



