estudiantes = [
    ("Ana", 85, 98, 78, 92),
    ("Luis", 88, 76, 95),
    ("Carlos", 100, 98),
    ("Maria", 70, 80, 75, 85, 90)
]

resultados = {}

for estudiante in estudiantes:
    nombre, *calificaciones = estudiante
    
    promedio = sum(calificaciones) / len(calificaciones)
    maxima = max(calificaciones)
    minima = min(calificaciones)
    
    datos = {
        "promedio": promedio,
        "maximo": maxima,
        "minimo": minima
    }
    
    resultados[nombre] = {**datos}

print("Resultados Ejercicio 1:")
for nombre, datos in resultados.items():
    print(nombre, datos)


mejor_nombre = ""
mejor_promedio = 0

for nombre, datos in resultados.items():
    if datos["promedio"] > mejor_promedio:
        mejor_promedio = datos["promedio"]
        mejor_nombre = nombre

print("Mayor promedio:", mejor_nombre, mejor_promedio)
