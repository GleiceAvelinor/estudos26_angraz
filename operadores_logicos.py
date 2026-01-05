#AND = para ser True tudo deve ser True
#OR = para ser True apenas 1 deve ser True
#NOT = inverte o valor lógico

print("Operadores Lógicos")

print(True and True)   # True
print(True and False)  # False
print(False and True)  # False
print(False and False) # False
print("-----------------------")
print(True or True)    # True
print(True or False)   # True
print(False or True)   # True
print(False or False)  # False
print("-----------------------")





saldo = 1000
saque = 300
limite = 500
conta_especial = True

saldo >= saque and conta_especial  
#True and True -> True


print(saldo >= saque and saque <= limite)  
#True and True -> True
print(saldo >= saque and saque > limite)   
#True and False -> False

print(saldo > saque and saque > 0)    
#True and True -> True

print(saldo > saque and saque < 0)   
#True and False -> False


print(saldo < saque or saque > 0)     
#False or True -> True

print(saldo < saque or saque < 0)     
#False or False -> False

print(not(saldo >= saque))           
#not(True) -> False

print(not(saldo < saque))             
#not(False) -> True
print("-----------------------")


contatos_emergencia = []

not contatos_emergencia  # Verifica se a lista de contatos de emergência está vazia
#not(False) -> True
contatos_emergencia.append("Maria")
not contatos_emergencia  # Verifica se a lista de contatos de emergência está vazia
#not(True) -> False
print("-----------------------")
usuario_logado = True
acesso_permitido = not usuario_logado  # Verifica se o acesso não é permitido
print("Acesso permitido:", acesso_permitido)  # Acesso permitido: False

not ""  # Verifica se a string está vazia
#not(True) -> True
not "Python"  # Verifica se a string não está vazia
#not(False) -> False
print("-----------------------")

