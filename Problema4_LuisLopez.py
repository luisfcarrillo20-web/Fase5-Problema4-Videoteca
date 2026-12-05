# Nombre: Luis Alfredo López Carrillo
# Grupo: 213022A_2204
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (213022)
# Problema 4: Videoteca digital
# Código fuente: autoría propia

# Matriz: [Título, Año de lanzamiento, Calificación, Género]
MATRIZ_CATALOGO = [
    ["Interestelar", 2014, 8.7, "Ciencia ficción"],
    ["Dune", 2021, 8.0, "Ciencia ficción"],
    ["Oppenheimer", 2023, 8.5, "Drama"],
    ["Avatar: El camino del agua", 2022, 7.6, "Ciencia ficción"],
    ["Spider-Man: No Way Home", 2021, 8.2, "Acción"],
    ["Joker", 2019, 8.4, "Drama"],
    ["The Batman", 2022, 7.8, "Acción"]
]

CALIFICACION_MINIMA = 8.0
ANIO_MINIMO = 2020


def contar_titulos(catalogo, calificacion_minima, anio_minimo):
    """Cuenta títulos que cumplen simultáneamente los dos criterios."""
    contador = 0
    for pelicula in catalogo:
        anio = pelicula[1]
        calificacion = pelicula[2]
        if calificacion >= calificacion_minima and anio >= anio_minimo:
            contador += 1
            print(f"Cumple: {pelicula[0]} | {anio} | {calificacion} | {pelicula[3]}")
    return contador


def main():
    """Ejecuta la consulta del catálogo y presenta el total encontrado."""
    print("======================================")
    print("          VIDEOTECA DIGITAL")
    print("======================================")
    print(f"Calificación mínima: {CALIFICACION_MINIMA}")
    print(f"Año mínimo: {ANIO_MINIMO}")
    print("--------------------------------------")
    total = contar_titulos(MATRIZ_CATALOGO, CALIFICACION_MINIMA, ANIO_MINIMO)
    print("--------------------------------------")
    print(f"Total de títulos que cumplen: {total}")
    print("======================================")


if __name__ == "__main__":
    main()
