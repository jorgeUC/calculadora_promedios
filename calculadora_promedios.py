## trabajo 01 sintaxis

# calculadora_promedios.py
# Programa para ingresar materias, calificaciones y calcular estadísticas

def ingresar_calificaciones():
    """Permite al usuario ingresar materias y calificaciones válidas."""
    materias = []
    calificaciones = []

    while True:
        materia = input("Ingrese el nombre de la materia (o presione Enter para terminar): ").strip()
        if materia == "":
            break

        # Validar la calificación
        while True:
            try:
                calificacion = float(input(f"Ingrese la calificación para {materia} (0 - 10): "))
                if 0 <= calificacion <= 10:
                    break
                else:
                    print(" La calificación debe estar entre 0 y 10.")
            except ValueError:
                print(" Entrada inválida. Debe ser un número.")

        materias.append(materia)
        calificaciones.append(calificacion)

        continuar = input("¿Desea ingresar otra materia? (s/n): ").strip().lower()
        if continuar != "s":
            break

    return materias, calificaciones


def calcular_promedio(calificaciones):
    """Calcula el promedio de una lista de calificaciones."""
    if not calificaciones:
        return 0
    return sum(calificaciones) / len(calificaciones)


def determinar_estado(calificaciones, umbral=5.0):
    """Devuelve los índices de las materias aprobadas y reprobadas."""
    aprobadas = []
    reprobadas = []
    for i, nota in enumerate(calificaciones):
        if nota >= umbral:
            aprobadas.append(i)
        else:
            reprobadas.append(i)
    return aprobadas, reprobadas


def encontrar_extremos(calificaciones):
    """Encuentra los índices de la calificación más alta y más baja."""
    if not calificaciones:
        return None, None
    indice_max = calificaciones.index(max(calificaciones))
    indice_min = calificaciones.index(min(calificaciones))
    return indice_max, indice_min


def main():
    print("===  Calculadora de Promedios ===\n")

    materias, calificaciones = ingresar_calificaciones()

    if not materias:
        print(" No se ingresaron materias. Finalizando el programa.")
        return

    promedio = calcular_promedio(calificaciones)
    aprobadas, reprobadas = determinar_estado(calificaciones)
    indice_max, indice_min = encontrar_extremos(calificaciones)

    print("\n===  Resumen de Calificaciones ===")
    for m, c in zip(materias, calificaciones):
        print(f"- {m}: {c:.2f}")

    print(f"\n Promedio general: {promedio:.2f}")

    if aprobadas:
        print("\n Materias aprobadas:")
        for i in aprobadas:
            print(f"  - {materias[i]} ({calificaciones[i]:.2f})")
    else:
        print("\n No hay materias aprobadas.")

    if reprobadas:
        print("\n Materias reprobadas:")
        for i in reprobadas:
            print(f"  - {materias[i]} ({calificaciones[i]:.2f})")
    else:
        print("\n No hay materias reprobadas.")

    if indice_max is not None and indice_min is not None:
        print(f"\n Mejor calificación: {materias[indice_max]} ({calificaciones[indice_max]:.2f})")
        print(f"Peor calificación: {materias[indice_min]} ({calificaciones[indice_min]:.2f})")

    print("\n Gracias por usar la Calculadora de Promedios. ¡Hasta pronto!")


if __name__ == "__main__":
    main()
