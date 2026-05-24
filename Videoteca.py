# Autor: Juan David Ortiz Sierra
# Grupo: 213022_464
# Ptograma: Ingenieria de sistemas 
# Codigo fente: autoria propia 



def contar_material_destacado(matriz, umbral_calificacion, anio_limite):
    """
    Módulo (función) para contar la cantidad de títulos que cumplen 
    con los criterios de calificación y año de lanzamiento.
    """
    contador = 0
    
    # Recorremos cada fila de la matriz
    for item in matriz:
        titulo = item[0]
        anio = item[1]
        calificacion = item[2]
        genero = item[3]
        
        # Lógica de Negocio: Validar calificación >= umbral Y año >= límite
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
            
    return contador

# 1. Crear la matriz con al menos 7 títulos
# Estructura: [Título, Año de Lanzamiento, Calificación (1-10), Género]
videoteca = [
    ["JoJo's Bizarre Adventure", 2012, 8.5, "Animación/Acción"],
    ["Overlord", 2015, 7.7, "Animación/Fantasía"],
    ["Berserk", 1997, 8.7, "Animación/Fantasía Oscura"],
    ["Goblin Slayer", 2018, 7.5, "Animación/Acción"],
    ["Interstellar", 2014, 8.6, "Ciencia Ficción"],
    ["The Dark Knight", 2008, 9.0, "Acción"],
    ["Pulp Fiction", 1994, 8.9, "Crimen"]
]

# 2. Definir los criterios para la búsqueda
# Puedes cambiar estos valores o usar un input() para que el usuario los digite
umbral_calificacion_usuario = 8.0
anio_limite_usuario = 2010

# 3. Llamar al módulo (función)
total_titulos = contar_material_destacado(videoteca, umbral_calificacion_usuario, anio_limite_usuario)

# 4. Salida: Mostrar el conteo total
print("--- Sistema de Búsqueda de la Videoteca Digital ---")
print(f"Criterios de búsqueda: Calificación >= {umbral_calificacion_usuario} y Año >= {anio_limite_usuario}")
print(f"Total de títulos que cumplen ambos criterios: {total_titulos}")