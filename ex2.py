import math # importação da biblioteca 'math' para usar comandos que utiliza da matemática

print(120 * '-') # printa 120 '-'
print("Programa que mostra a hipotenusa de um triângulo através dos valores dos catetos adjascente e ordenado") # explica o que o programa faz

cateto_adjascente = int(input('Digite o cateto adjascente:')) # pegando o valor do cateto adjascente
cateto_ordenado = int(input('Digite o cateto ordenado:')) # pegando o valor do cateto ordenado

hipotenusa = math.sqrt(math.pow(cateto_adjascente, 2) * math.pow(cateto_ordenado, 2)) # para calcular a hipotenusa elevamos os catetos ao quadrado, multiplicamos eles e depois tiramos a raiz quadrada dele

print(f"A hipotenusa é igual a: {hipotenusa}") # mostrando o resultado da hipotenusa

