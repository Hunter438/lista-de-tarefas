from time import sleep
tarefas = []
def menu():
    print('-=' * 30)
    print('1 - Adicionar tarefa')
    print('2 - Listar tarefa')
    print('3 - Remover tarefa')
    print('0 - Sair')
    print('-=' * 30)
def adicionarTarefa(tarefas):
    novaTarefa = input('Escreva uma nova tarefa: ')
    tarefas.append(novaTarefa)
    if novaTarefa == '':
        print('Nenhuma tarefa foi confirmada.')
    else:
        print('Tarefa adicionada com sucesso!')
def listarTarefa(tarefas):
    if len(tarefas) == 0:
        print('Nenhuma tarefa cadastrada.')
    else:
        print('Lista de tarefas:')
        for i, t in enumerate(tarefas, start=1):
            print(f'{i}. {t}')
def removerTarefa(tarefas):
    if not tarefas:
        print('Nenhuma tarefa para remover.')
        return
    listarTarefa(tarefas)
    pos = int(input('Digite o número da tarefa para remover: ')) - 1
    if 0 <= pos < len(tarefas):
        tarefas.pop(pos)
        print('Tarefa removida com sucesso!')
    else:
        print('Número inválido!')


while True:
    menu()
    try:
        opc = int(input('Escolha uma opção: '))
    except (ValueError, TypeError):
        print('ERRO: escolha uma opção válida: ')
        continue

    if opc == 1:
        adicionarTarefa(tarefas)
        sleep(1)
    elif opc == 2:
        listarTarefa(tarefas)
        sleep(1)
    elif opc == 3:
        removerTarefa(tarefas)
        sleep(1)
    elif opc == 0:
        print('Volte sempre!')
        break
    else:
        print('Opção inválida! Tente de novo.')
        continue