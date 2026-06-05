from datetime import date

def leer_anio(mensaje, anio_min=1900, anio_max=None):
    """
    Solicita al usuario su año de nacimiento y valida la entrada.

    Parámetros:
    - mensaje: Texto que se mostrará al usuario.
    - anio_min: Año mínimo permitido.
    - anio_max: Año máximo permitido.
    """

    # Si no se especifica un año máximo,
    # se utiliza automáticamente el año actual.
    if anio_max is None:
        anio_max = date.today().year

    # Solicita el dato al usuario y elimina espacios en blanco.
    texto = input(mensaje).strip()

    # Verifica que la entrada contenga únicamente dígitos.
    if not texto.isdigit():
        raise ValueError("Debe ingresar un número entero válido.")

    # Convierte el texto a número entero.
    anio = int(texto)

    # Valida que el año esté dentro del rango permitido.
    if anio < anio_min or anio > anio_max:
        raise ValueError(
            f"El año debe estar entre {anio_min} y {anio_max}."
        )

    # Retorna el año validado.
    return anio


def calcular_edad(anio_nacimiento):
    """
    Calcula la edad aproximada usando el año actual.
    """
    anio_actual = date.today().year
    return anio_actual - anio_nacimiento


def main():
    """
    Función principal del programa.
    """
    print("=== Calculadora de Edad ===")

    try:
        # Solicita el año de nacimiento.
        anio_nacimiento = leer_anio(
            "Ingrese su año de nacimiento: "
        )

        # Calcula la edad.
        edad = calcular_edad(anio_nacimiento)

        # Muestra el resultado.
        print(f"Tienes aproximadamente {edad} años.")

        print(
            "Nota: Si aún no has cumplido años este año, "
            "tu edad real puede ser un año menor."
        )

    except ValueError as error:
        # Manejo de errores de entrada.
        print(f"Error: {error}")


if __name__ == "__main__":
    main()