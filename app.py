# Calculadora de consumo de energia elétrica

print("=== Calculadora de Consumo de Energia ===\n")

# Entrada de dados
aparelho = input("Digite o nome do aparelho: ")
potencia = float(input("Digite a potência (em watts): "))
horas_dia = float(input("Quantas horas por dia ele é usado: "))

# Cálculo
consumo_mensal = (potencia * horas_dia * 30) / 1000

# Valor fixo da energia (R$)
valor_kwh = 0.75
custo = consumo_mensal * valor_kwh

# Saída
print("\n--- Resultado ---")
print(f"Aparelho: {aparelho}")
print(f"Consumo estimado: {consumo_mensal:.2f} kWh/mês")
print(f"Custo estimado: R$ {custo:.2f}")