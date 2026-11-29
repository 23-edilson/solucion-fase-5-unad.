# Módulo: Función para calcular la clasificación de compromiso
def clasificar_compromiso(duracion, clics):
    """Evalúa la duración (segundos) y los clics para retornar el nivel de compromiso."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# Programa principal
def main():
    # Datos iniciales: Matriz con al menos 5 sesiones
    # Formato por fila: [ID del Cliente, Duración (segundos), Número de clics]
    sesiones = [
        ["CLI-001", 240, 12],  # Cumple Alto (>180 y >8)
        ["CLI-002", 45, 5],  # Cumple Bajo (<60)
        ["CLI-003", 150, 6],  # Cumple Medio (caso intermedio)
        ["CLI-004", 300, 2],  # Cumple Bajo (<3 clics)
        ["CLI-005", 195, 10],  # Cumple Alto (>180 y >8)
        ["CLI-006", 180, 8],  # Cumple Medio (valores límite exactos)
    ]

    # Salida: Informe final
    print("=" * 45)
    print(f"{'ID DEL CLIENTE':<20} | {'NIVEL DE COMPROMISO'}")
    print("=" * 45)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        # Llamado a la función modular
        nivel = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<20} | {nivel}")

    print("=" * 45)


# Ejecución del programa
if __name__ == "__main__":
    main()