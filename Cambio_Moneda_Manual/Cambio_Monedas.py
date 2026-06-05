from decimal import Decimal, InvalidOperation, getcontext, ROUND_HALF_UP

# Configurar redondeo financiero habitual
getcontext().rounding = ROUND_HALF_UP


def leer_decimal(mensaje, minimo=None, estricto=False):
    """
    Lee un número decimal desde consola.
    """
    texto = input(mensaje).strip().replace(",", ".")

    try:
        valor = Decimal(texto)
    except InvalidOperation:
        raise ValueError(
            "Número inválido. Use solo dígitos y separador decimal."
        )

    if minimo is not None:
        minimo = Decimal(str(minimo))

        if (estricto and valor <= minimo) or \
           (not estricto and valor < minimo):
            comparacion = ">" if estricto else ">="
            raise ValueError(
                f"El valor debe ser {comparacion} {minimo}."
            )

    return valor


def main():
    print("=== Conversor de Divisas ===")

    try:
        # Nombre de la moneda local
        moneda_local = input(
            "Nombre/código de tu moneda local (ej. PEN): "
        ).strip() or "moneda local"

        # Tipo de cambio
        tc = leer_decimal(
            "Ingrese el tipo de cambio (1 USD = ?): ",
            minimo=0,
            estricto=True
        )

        # Menú de opciones
        opcion = input(
            "\nSeleccione una opción:\n"
            "1. USD → Moneda local\n"
            "2. Moneda local → USD\n"
            "Opción: "
        ).strip()

        if opcion == "1":
            usd = leer_decimal(
                "Ingrese el monto en USD: ",
                minimo=0
            )

            monto_local = (usd * tc).quantize(
                Decimal("0.01")
            )

            print(
                f"{usd.quantize(Decimal('0.01'))} USD equivalen a "
                f"{monto_local} {moneda_local} "
                f"(TC utilizado: {tc})."
            )

        elif opcion == "2":
            monto_local = leer_decimal(
                f"Ingrese el monto en {moneda_local}: ",
                minimo=0
            )

            usd = (monto_local / tc).quantize(
                Decimal("0.01")
            )

            print(
                f"{monto_local.quantize(Decimal('0.01'))} "
                f"{moneda_local} equivalen a "
                f"{usd} USD "
                f"(TC utilizado: {tc})."
            )

        else:
            print("Opción inválida. Debe elegir 1 o 2.")

    except (ValueError, InvalidOperation) as error:
        print(f"Entrada inválida: {error}")


if __name__ == "__main__":
    main()