def calcular_imc(peso: float, altura: float) -> float:
    if peso <= 0 or altura <= 0:
        return -1.0
    imc = peso / (altura ** 2)
    return round(imc, 1)

VERMELHO = "\033[31m"
VERDE = "\033[32m"
AMARELO = "\033[33m"
RESET = "\033[0m"

imc = calcular_imc(70, 1.75)
print(f"{VERDE} IMC: {imc}{RESET}")

imc2 = calcular_imc(95, 1.70)
print(f"{AMARELO} IMC: {imc2}{RESET}")

invalido = calcular_imc(-5, 1.70)
print(f"{VERMELHO} IMC: {invalido}{RESET}")