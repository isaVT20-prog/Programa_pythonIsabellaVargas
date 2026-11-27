#Nombre: Isabella Vargas Torres.
#Grupo: 553.
#Programa: Ingeniería de sistemas.
#Centro: Zona centro Sur, Palmira.
# Problema 5: Horas trabajadas por semana


horas_equipo = [
    ["Katherine",7,7,7,8,7],
    ["Francisco",8,8,8,8,8],
    ["Lucia",9,10,8,9,8],
    ["Alejandro",7,8,8,9,9],
]

UMBRAL_HORAS = 40


def calcular_jornada(matriz):
    """
    Recibe una fila de la matriz y devuelve:
    (total de horas semanales, clasificación de la jornada)
    """
    total = sum(matriz[1:6])
    
    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"  
    else:
        clasificacion = "Horario estandar"
    
    return total, clasificacion
        

print("INFORME DE HORAS SEMANALES")
print("-" *50)
for fila in horas_equipo: 
    nombre = fila[0]
    total, clasificacion = calcular_jornada(fila)
    print(f"Recurso: {nombre}, Total horas: {total}, Jornada: {clasificacion}")
    