# Videoteca digital: contar títulos populares y recientes

# Matriz del catálogo: [Título, Año de lanzamiento, Calificación, Género]
catalogo = [
    ["Inception", 2010, 8.8, "Ciencia ficción"],
    ["Parasite", 2019, 8.6, "Thriller"],
    ["Coco", 2017, 8.4, "Animación"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Avatar", 2009, 7.9, "Ciencia ficción"],
    ["Oppenheimer", 2023, 8.3, "Drama"],
    ["Cats", 2019, 3.5, "Musical"],
    ["Titanic", 1997, 7.9, "Romance"],
]


def contar_titulos(matriz, umbral_calificacion, anio_limite):
    """Cuenta los títulos con calificación >= umbral Y año >= año límite."""
    contador = 0
    for titulo in matriz:
        anio = titulo[1]
        calificacion = titulo[2]
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
    return contador


# Criterios definidos
umbral = 8.0
anio_minimo = 2015

total = contar_titulos(catalogo, umbral, anio_minimo)

print(f"Criterios: calificación >= {umbral} y año >= {anio_minimo}")
print(f"Títulos que cumplen ambos criterios: {total}")