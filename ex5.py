import random # importação da biblioteca 'random'

print(120 * '-') # printa 120 '-'
print('Programa para sortear quem irá apagar o quadro para o professor') # explica o que o programa faz

# lendo os nomes dos 4 alunos
aluno1 = input("Digite o nome do 1º aluno: ")
aluno2 = input("Digite o nome do 2º aluno: ")
aluno3 = input("Digite o nome do 3º aluno: ")
aluno4 = input("Digite o nome do 4º aluno: ")

lista_alunos = [aluno1, aluno2, aluno3, aluno4] # colocando os alunos em uma lista

alunos = random.choice(lista_alunos) # escolhe um nome da lista e guarda na variável 'alunos'

print(f'Quem irá apagar o quadro será: {alunos}') # mostra quem foi o sorteado 