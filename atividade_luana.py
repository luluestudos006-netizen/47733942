from os import system
from datetime import datetime

def calcular_rendimento(valor_inicial, juros_mensal, tempo_meses):
    resultado = valor_inicial * (1 + juros_mensal / 100) ** tempo_meses
    return resultado

def mostrar_valor(numero):
    return f"R$ {numero:.2f}".replace(".", ",")

system("cls") # limpa a tela

print("Opcoes de investimento:")
print("1 - CDB")
print("2 - LCI")

try: # verifica se os dados digitados estao corretos
    investimento = input("Escolha o tipo de investimento: ")
    valor_inicial = float(input("Digite o valor inicial aplicado: "))
    juros_mensal = float(input("Digite a taxa de juros mensal: "))
    tempo_meses = int(input("Digite o prazo em meses: "))

    data_inicio = datetime.now() # pega a data atual
    valor_final = calcular_rendimento(valor_inicial, juros_mensal, tempo_meses)

    mes_final = data_inicio.month + tempo_meses # soma o mes atual com o prazo
    ano_final = data_inicio.year # pega o ano atual

    while mes_final > 12: # se passar de dezembro, aumenta o ano
        mes_final = mes_final - 12
        ano_final = ano_final + 1

    data_final = datetime(ano_final, mes_final, data_inicio.day)

except ValueError:
    print("Erro: informe os dados numericos corretamente.")

else:
    print("\nDados da aplicacao")
    print("Investimento escolhido:", investimento)
    print("Valor inicial:", mostrar_valor(valor_inicial))
    print("Juros mensal:", juros_mensal, "% ao mes")
    print("Tempo da aplicacao:", tempo_meses, "meses")
    print("Valor final:", mostrar_valor(valor_final))
    print("Data inicial:", data_inicio.strftime("%d/%m/%Y"))
    print("Data final:", data_final.strftime("%d/%m/%Y"))

input("\nPressione Enter para encerrar...")
