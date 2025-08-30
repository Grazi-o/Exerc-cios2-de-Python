import math # importação da biblioteca 'math' para usar comandos que utiliza da matemática

print(120 * '-') # printa 120 '-'
print("Programa que transforma um número decimal em um inteiro") # explica o que o programa faz

#criando a variável para guardar o número decimal e depois o inteiro
numero = float(input("Digite um número decimal:"))
numero_int = math.trunc(numero)

# colocando para mostrar o numero que foi digitado e depois mostrando ele inteiro com o 'math.trunc'
print(f"O número {numero} inteiro fica: {numero_int}")