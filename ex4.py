import math # importação da biblioteca 'math' para usar comandos que utiliza da matemática

print(120 * '-') # printa 120 '-'
print('Programa para sortear a ordem de apresentação') # explica o que o programa faz

angulo = float(input("Digite o ângulo em graus: ")) # lendo o ângulo

radiano = math.radians(angulo) # convertendo para radianos, porque com graus a biblioteca 'math' não consegue trabalhar

# calculando o seno, o cosseno e a tangente
seno = math.sin(radiano)
cosseno = math.cos(radiano)
tangente = math.tan(radiano)

# mostrando o resultado 
print(f"Para o ângulo de {angulo}° temos:")
print(f"Seno = {seno:.4f}")
print(f"Cosseno = {cosseno:.4f}")
print(f"Tangente = {tangente:.4f}")