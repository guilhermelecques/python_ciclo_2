def classificar_imc(imc: float, verificar_risco: bool = True) -> tuple:
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 25:
        classificacao = "Peso normal ✅"
    elif imc < 30:
        classificacao = "Sobrepeso ⚠️"
    else:
        classificacao = "Obesidade ❌"

    if verificar_risco and imc >= 30.0:
        alerta = "Risco cardiovascular elevado 🚨"
    else:
        alerta = ""
    return classificacao, alerta
VERMELHO = "\033[31m"
VERDE = "\033[32m"
AMARELO = "\033[33m"
RESET = "\033[0m"

classif, alerta = classificar_imc(22.9)
print(f"{VERDE} {classif} {alerta }{RESET}")

classif2, alerta2 = classificar_imc(32.9)
print(f"{VERMELHO} {classif2} {alerta2} {RESET}")

classif3, alerta3 = classificar_imc(27.3, verificar_risco=False)
print(f"{AMARELO} {classif3} {alerta3} {RESET}")
