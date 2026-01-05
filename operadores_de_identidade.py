curso = "Python"
print(curso == "Python")  
print(curso == "python")  
print(curso != "Java") 
print(curso == "Java") 
print("-----------------------")

curso = "Curso de Python"
frutas = ["banana", "laranja", "maçã"]
saques = [100, 200, 300]

"Python" in curso
#True
"python" in curso  
#False
"maçã" in frutas  
#True
"maçã" not in frutas  
400 in saques  
#False
400 not in saques 
#True
print("-----------------------")

curso = "Python"
nome_curso = curso
saldo, limite = 2000, 5000

print(nome_curso is curso)  # Verifica se nome_curso e curso referenciam o mesmo objeto
print(saldo is limite)      # Verifica se saldo e limite referenciam o mesmo
print(saldo is not limite)  # Verifica se saldo e limite não referenciam o mesmo objeto
print("-----------------------")
