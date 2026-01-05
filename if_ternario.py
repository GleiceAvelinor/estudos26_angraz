saldo = 300
saque = 500


status = "Sucesso" if saldo >= saque else "Falha"
print(f" {status} ao realizar saque" )
print("Obrigado por ser nosso cliente.")


print("-----------------------")

saldo = 500
saque = 500

staus = ("Saque realizado com sucesso!" if saldo >= saque
          else "Saldo insuficiente para saque.")
print(staus)
print("Obrigado por ser nosso cliente.")
