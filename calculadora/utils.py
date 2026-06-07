def validar_binario(cadena_binaria):
    if not cadena_binaria:
        return False
    for caracter in cadena_binaria:
        if caracter not in ('0', '1'):
            return False
    return True

def binario_a_decimal(cadena_binaria):
    decimal = 0
    potencia = 0
    for digito in reversed(cadena_binaria):
        if digito == '1':
            decimal += 2 ** potencia
        potencia += 1
    return decimal

def binario_a_octal(cadena_binaria):
    numero_decimal = binario_a_decimal(cadena_binaria)
    if numero_decimal == 0:
        return "0"
    octal_residuo = ""
    while numero_decimal > 0:
        residuo = numero_decimal % 8
        octal_residuo = str(residuo) + octal_residuo
        numero_decimal = numero_decimal // 8
    return octal_residuo