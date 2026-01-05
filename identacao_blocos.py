def sacar(valor):
    saldo =1000
    limite_saque  = 300
    
    if saldo >= valor:
        print("Saque realizado com sucesso!")
        
        if valor <= limite_saque:
            print("Valor dentro do limite de saque.")
        else:
            print("Valor excede o limite de saque.")
    else:
        print("Saldo insuficiente para saque.")
    print("Obgrigado por ser nosso cliente.")     
    
sacar(200)
sacar(400)
sacar(1200)
