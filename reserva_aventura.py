def solicitar_numero(mensaje, tipo=float, minimo=None, minimo_inclusivo=False):
    while True:
        try:
            valor = tipo(input(mensaje))
            if minimo is not None:
                if minimo_inclusivo and valor < minimo:
                    print(f"  El valor debe ser mayor o igual a {minimo}. Intenta de nuevo.")
                    continue
                elif not minimo_inclusivo and valor <= minimo:
                    print(f"  El valor debe ser mayor a {minimo}. Intenta de nuevo.")
                    continue
            return valor
        except ValueError:
            print("  Entrada invalida. Ingresa un numero valido.")


def calcular_reserva():
    print("\n" + "=" * 50)
    print("   CALCULADORA DE RESERVA - ACTIVIDAD DE AVENTURA")
    print("=" * 50)

    nombre_actividad = input("\nNombre de la actividad: ").strip() or "Actividad de aventura"

    precio_base = solicitar_numero("Precio base por persona (COP): $", float, minimo=0)
    num_personas = solicitar_numero("Numero de personas: ", int, minimo=0)
    comision_pct = solicitar_numero("Porcentaje de comision de la plataforma (%): ", float, minimo=0, minimo_inclusivo=True)

    subtotal = precio_base * num_personas
    comision = subtotal * (comision_pct / 100)
    total = subtotal + comision

    print("\n" + "-" * 50)
    print(f"  Actividad       : {nombre_actividad}")
    print(f"  Precio por pax  : ${precio_base:,.0f} COP")
    print(f"  Personas        : {num_personas}")
    print(f"  Subtotal        : ${subtotal:,.0f} COP")
    print(f"  Comision ({comision_pct:.1f}%) : ${comision:,.0f} COP")
    print("-" * 50)
    print(f"  TOTAL A PAGAR   : ${total:,.0f} COP")
    print("=" * 50 + "\n")


if __name__ == "__main__":
    calcular_reserva()
