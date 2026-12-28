ganado = float(input("¿Cuánto hiciste hoy en Rappi? "))
gasolina = float(input("¿Cuánto gastaste en gasolina? "))
libre = ganado - gasolina
print(f"Te quedaron ${libre:,.0f} libres hoy.")