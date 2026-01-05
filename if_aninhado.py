conta_normal = False
conta_universitaria = True
saldo = 300
saque = 500
cheque_especial = 500

if conta_normal:
    if saldo >= saque:
        print("Saque realizado com sucesso!")
    elif saque <= (saldo + cheque_especial):
        print("Saque realizado com sucesso utilizando cheque especial!" )
    else:
        print("Saldo insuficiente para saque.")
elif conta_universitaria:
    if saque <= 500:
        if saldo >= saque:
            print("Saque realizado com sucesso!")
        else:
            print("Saldo insuficiente para saque.")
    else:
        print("Saque excede o limite permitido para conta universitária.")
print("Obrigado por ser nosso cliente.")
print("-----------------------")


    
    