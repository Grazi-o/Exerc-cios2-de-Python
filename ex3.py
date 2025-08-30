import random # importação da biblioteca 'random'

print(120 * '-') # printa 120 '-'
print('Programa para sortear a ordem de apresentação') # explica o que o programa faz

# lendo os nomes dos alunos
aluno1 = input("Digite o nome do 1º aluno: ")
aluno2 = input("Digite o nome do 2º aluno: ")
aluno3 = input("Digite o nome do 3º aluno: ")
aluno4 = input("Digite o nome do 4º aluno: ")

lista_alunos = [aluno1, aluno2, aluno3, aluno4] # colocando os alunos em uma lista

random.shuffle(lista_alunos) # embaralha a lista

print(f'A ordem de apresentação será essa: {lista_alunos}') # mostra a ordem formada