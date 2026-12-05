def calcular_imc_medio(lista_imcs: list) -> float:
    if len(lista_imcs) == 0:
        return 0.0
    media = sum(lista_imcs) / len(lista_imcs)
    return round(media, 1)

def contar_classificacoes(lista_imcs: list) -> tuple:
    abaixo = 0
    normal = 0
    sobrepeso = 0
    obesidade = 0
    for imc in lista_imcs:
        classificacao, alerta = classificar_imc(imc)
        if classificacao == "Abaixo do peso":
            abaixo += 1
        elif classificacao == "Peso normal ✅":
            normal += 1
        elif classificacao == "Sobrepeso ⚠️":
            sobrepeso += 1
        else:
            obesidade += 1
    return abaixo, normal, sobrepeso, obesidade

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

def relatorio_diario_clinica(nome_unidade: str, lista_imcs: list) -> None:
    VERMELHO = "\033[31m"
    VERDE = "\033[32m"
    AMARELO = "\033[33m"
    RESET = "\033[0m"

    print("╔══════════════════════════════════╗")
    print(f"║  📊 RELATÓRIO — TURNO: {nome_unidade.upper()}     ║")
    print("╠══════════════════════════════════╣")

    if len(lista_imcs) == 0:
        print(f"{AMARELO} Nenhum paciente triado ainda.{RESET}")
    else:
        media = calcular_imc_medio(lista_imcs)
        abaixo, normal, sobrepeso, obesidade = contar_classificacoes(lista_imcs)

        print(f" Pacientes triados : {len(lista_imcs)}")
        print(f" IMC médio         : {media}")
        print("───────────────────────────────")
        print(f" Abaixo do peso    : {abaixo}")
        print(f"{VERDE} Peso normal       : {normal}{RESET}")
        print(f"{AMARELO} Sobrepeso         : {sobrepeso}{RESET}")
        print(f"{VERMELHO} Obesidade         : {obesidade}{RESET}")

    print("╚══════════════════════════════════╝")


imcs_manha = [22.9, 32.9, 19.5, 27.3, 24.0, 35.1, 21.0]
relatorio_diario_clinica("Manhã", imcs_manha)

print()

relatorio_diario_clinica("Tarde", [])