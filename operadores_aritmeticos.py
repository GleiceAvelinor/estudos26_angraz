# Operadores Aritméticos
# Adição
soma = 10 + 5
print("Soma: ", soma)
# Subtração
subtracao = 10 - 5
print("Subtração: ", subtracao)
# Multiplicação
multiplicacao = 10 * 5
print("Multiplicação: ", multiplicacao)
# Divisão
divisao = 10 / 5
print("Divisão: ", divisao)
# Divisão Inteira
divisao_inteira = 4 // 3
print("Divisão Inteira: ", divisao_inteira)
# Exponenciação
exponenciacao = 10 ** 5
print("Exponenciação: ", exponenciacao)
# Resto da Divisão (Módulo)
resto_divisao = 10 % 5
print("Resto da Divisão: ", resto_divisao)

print("-----------------------")

print("Olá, " + "mundo!") #Concatenação de strings
print("Repetição: " + "Python " * 3) #Repetição de strings
pow(4,2) # Função de exponenciação
4**2 # Operador de exponenciação

# Precedência dos operadores
# 1. Parênteses
resultado = 10 + 5 * 2
print("Resultado sem parênteses: ", resultado) #20
resultado = (10 + 5) * 2
print("Resultado com parênteses: ", resultado) #30
# 2. Exponenciação
resultado = 2 + 3 ** 2 * 2
print("Resultado com exponenciação: ", resultado) #20
# 3. Multiplicação e Divisão
resultado = 20 / 5 * 2
print("Resultado com multiplicação e divisão: ", resultado) #8.0
# 4. Adição e Subtração
resultado = 10 - 2 + 3
print("Resultado com adição e subtração: ", resultado) #11
# Operadores Aritméticos com variáveis
a = 15
b = 4
soma = a + b
print("Soma de a e b: ", soma)
subtracao = a - b
print("Subtração de a e b: ", subtracao)
multiplicacao = a * b   
print("Multiplicação de a e b: ", multiplicacao)
divisao = a / b
print("Divisão de a e b: ", divisao)
divisao_inteira = a // b
print("Divisão Inteira de a e b: ", divisao_inteira)
exponenciacao = a ** b
print("Exponenciação de a e b: ", exponenciacao)
resto_divisao = a % b
print("Resto da Divisão de a e b: ", resto_divisao) 

# Misturando tipos de dados
print("Concatenação de strings: ", "Olá, " + "mundo!")
print("Repetição de strings: ", "Python " * 3)
print("Soma de inteiro e float: ", 10 + 5.5)
print("Multiplicação de string e inteiro: ", "Python " * 2)     

#