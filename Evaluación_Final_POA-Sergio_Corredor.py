# Nombre del estudiante: Sergio Andres Corredor Angel
# Grupo: 213022_945
# Programa: Ingenieria de Inteligencia Artificial y Ciencia de Datos
# Código Fuente: autoría propia


sesiones =[
    ['S001', 220, 12],
    ['S002', 60, 6],
    ['S003', 45, 15],
    ['S004', 300, 80],
    ['S005', 180, 60],
    ['S006', 80, 30],
    ['S007', 20, 2],
    ['S008', 60, 1]
] # se ingresan las sesiones con las que se evaluara el nivel de compromiso

def clasificar_compromiso(duracion, numclicks): # definimos la funcion y los parametros del ejercicio
    if duracion > 180 and numclicks > 8:
        return 'Alto'
    elif duracion < 60 or numclicks < 3:
        return 'Bajo'
    else:
        return 'Medio'  

# Vamos a generar la salida conforme a la funcion
# asignamos las variables con base a Sesiones

print(f"\n") # print para un salto de linea
print(f"**** Resultados De Compromiso x cliente ****\n") # print parael titulo
for i in sesiones:
    id_Cliente = i[0] # lugar # 1 de la lista
    duracion = i[1] # lugar # 2 de la lista
    numclicks = i[2] # lugar # 3 de la lista
    nivel = clasificar_compromiso(duracion, numclicks) #sentencia de asignacion para ejecutar la funcion
    print(f"Numero de Cliente: {id_Cliente} | Nivel de Compromiso: {nivel}") # print para mostrar el resulado

print(f"\n") # print para un salto de linea
