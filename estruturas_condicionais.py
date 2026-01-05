import sys

saldo = 2000
saque  = float(input("Informe o valor do saque: "))


if saldo >= saque:
    print("Saque realizado com sucesso!")

if saldo < saque:
    print("Saldo insuficiente para saque.")


print("Obrigado por ser nosso cliente.")

print("-----------------------")

saldo = 1500
limite_saque = 500
saque = float(input("Informe o valor do saque: "))
if saldo <= limite_saque:
    print("Saque dentro do limite permitido.")
else:
    print("Saque excede o limite permitido.")
print("Obrigado por ser nosso cliente.")
print("-----------------------")

opcao = int(input("Informe uma opção:[1] Sacar \n [2] Extrato: "))

if opcao == 1:
    valor = float(input("Informe o valor do saque: "))
    print(f"Saque de R$ {valor} realizado com sucesso!")
elif opcao == 2:
    print("Exibindo extrato...")
else:
    print("Opção inválida. Por favor, selecione uma opção válida.")
    sys.exit()
print("Obrigado por ser nosso cliente.")
print("-----------------------")

# --- IGNORE ---
print("Arquivo estruturas_condicionais.py executado com sucesso!")
