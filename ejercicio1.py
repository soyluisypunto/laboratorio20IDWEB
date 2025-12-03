
def calcular_salario(salario_base, horas_extras, pago_hora_extra, bono, afp, salud):
    salario_bruto = salario_base + (horas_extras * pago_hora_extra) + bono
    
    descuento_afp = salario_base * afp / 100
    descuento_salud = salario_base * salud / 100
    
    descuento_total = descuento_afp + descuento_salud
    
    salario_neto = salario_bruto - descuento_total
    
    print(f"Salario Bruto: {salario_bruto:.2f}")
    print(f"Descuento AFP: {descuento_afp:.2f}")
    print(f"Descuento Salud: {descuento_salud:.2f}")
    print(f"Descuento Total: {descuento_total:.2f}")
    print(f"Salario Neto: {salario_neto:.2f}")
    
    return salario_bruto, descuento_total, salario_neto

salario_base = float(input("Ingrese su salario base: "))
horas_extras = int(input("Ingrese las horas extra que trabajo: "))
pago_hora_extra = float(input("Ingre el pago por hora extra: "))
bono = float(input("Ingrese el bono adicional que se le dio: "))
afp = float(input("Ingrese el procentaje de descuento AFP: "))
salud = float(input("Ingrese el porcentaje de descuento en salud: "))


calcular_salario(salario_base, horas_extras, pago_hora_extra, bono, afp, salud)
