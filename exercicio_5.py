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

def verificar_pressao(sistolica: int, diastolica: int) -> str:
    if sistolica >= 180 or diastolica >= 120:
        classificacao = "Crise Hipertensiva 🚨"
    elif sistolica >= 140 or diastolica >= 90:
        classificacao = "Hipertensão ⚠️"
    elif sistolica >= 130 or diastolica >= 80:
        classificacao = "Pressão Elevada"
    else:
        classificacao = "Normal ✅"
    return classificacao


def definir_prioridade(classif_imc: str, classif_pressao: str) -> str:
    if classif_pressao == "Crise Hipertensiva 🚨":
        prioridade = "URGENTE 🚨"
    elif classif_imc == "Obesidade ❌" or classif_pressao == "Hipertensão ⚠️":
        prioridade = "Prioritário ⚠️"
    else:
        prioridade = "Normal"
    return prioridade


def emitir_ficha_completa(nome: str, idade: int, peso: float, altura: float, sistolica: int, diastolica: int) -> None:
    VERMELHO = "\033[31m"
    RESET = "\033[0m"

    imc = calcular_imc(peso, altura)
    classif_imc, alerta = classificar_imc(imc)
    classif_pressao = verificar_pressao(sistolica, diastolica)
    prioridade = definir_prioridade(classif_imc, classif_pressao)

    print("====================================")
    print("  🏥 CLÍNICA VIDA+ — FICHA COMPLETA")
    print("====================================")
    print(f"Paciente   : {nome}")
    print(f"Idade      : {idade} anos")
    print(f"IMC        : {imc} — {classif_imc}")
    if alerta:
        print(f"{VERMELHO}Alerta IMC : {alerta}{RESET}")
    print(f"Pressão    : {sistolica}/{diastolica} mmHg — {classif_pressao}")
    print("")
    if prioridade == "URGENTE 🚨":
        cor = VERMELHO
    elif prioridade == "Normal":
        cor = ""
    else:
        cor = "------------------------------------"
    print(f"{cor}PRIORIDADE : {prioridade}{RESET}")
    print("====================================")

emitir_ficha_completa(
    nome="Carlos Andrade",
    idade=58,
    peso=95,
    altura=1.70,
    sistolica=185,
    diastolica=110
)
print()
emitir_ficha_completa(
    nome="Beatriz Lima",
    idade=29,
    peso=60,
    altura=1.65,
    sistolica=118,
    diastolica=76
)