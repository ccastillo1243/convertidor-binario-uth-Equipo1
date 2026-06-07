from django.shortcuts import render
from .utils import validar_binario, binario_a_decimal, binario_a_octal

def index(request):
    resultado = None
    error = None
    binario = ""
    tipo_conversion = ""

    if request.method == "POST":
        binario = request.POST.get("binario", "").strip()
        tipo_conversion = request.POST.get("tipo_conversion", "")

        if not validar_binario(binario):
            error = "Entrada inválida. Ingresa solo 0 y 1, y no dejes el campo vacío."
        else:
            if tipo_conversion == "decimal":
                resultado = binario_a_decimal(binario)
            elif tipo_conversion == "octal":
                resultado = binario_a_octal(binario)

    contexto = {
        "resultado": resultado,
        "error": error,
        "binario": binario,
        "tipo_conversion": tipo_conversion
    }
    return render(request, "calculadora/index.html", contexto)