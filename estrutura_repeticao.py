texto = input("Digite um texto:     ")
VOGAIS = "AEIOUaeiou"

for letra in texto:
    if letra in VOGAIS:
        print(letra)
print("Fim do programa.")
print("-----------------------")

texto = ""
VOGAIS = "AEIOUaeiou"

for letra in texto:
    if letra in VOGAIS:
        print(letra)
else:
    print("O texto está vazio.")
print("Fim do programa.")
