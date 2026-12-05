def emitir_ficha(nome: str, idade: int, peso: float, altura: float) -> None:
    imc = calcular_imc(peso, altura)
    classif, alerta = classificar_imc(imc)
    VERMELHO = "\033[31m"
    VERDE = "\033[32m"
    AMARELO = "\033[33m"
    RESET = "\033[0m"

    print("====================================")
    print("🏥 CLÍNICA VIDA+ — TRIAGEM")
    print("====================================")
    print(f"Paciente : {nome}")
    print(f"Idade : {idade}")
    print(f"Peso/Alt : {peso} kg / {altura} m")
    print("------------------------------------")
    print(f"IMC     : {imc}")

    if classif == "Peso normal ✅":
        cor = VERDE
    elif classif == "Obesidade ❌":
        cor = VERMELHO
    elif classif == "Sobrepeso ⚠️":
        cor = AMARELO
    else:
        cor = ""
    if alerta:
        print(f"{cor} Classificação: {classif} {alerta} {RESET}")
    else:
        print(f"{cor} Classificação: {classif} {RESET}")
    print("====================================")

def calcular_imc(peso: float, altura: float) -> float:
    if peso <= 0 or altura <= 0:
        return -1.0
    imc = peso / (altura ** 2)
    return round(imc, 1)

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

emitir_ficha("Maria Souza", 34, 70, 1.75)
print()
emitir_ficha("João Pedro", 45, 95, 1.70)