tarefas = []

def adicionar_tarefa():
    while True:
        print('Opção selecionada foi: "Adicionar Tarefa".\n')
        tarefa_adicionada = input('Digite a tarefa que deseja adicionar: ')
        tarefas.append(tarefa_adicionada)
        print('Tarefa adicionada com sucesso!')

        retorno = input('Deseja adicionar mais tarefas? [S/N]: ').upper()
        if retorno != 'S':
            break

def visualizar_tarefa():
    print('Opção selecionada foi: visualizar tarefas.')
    if not tarefas:
        print('A lista está vazia')
    else:
        for i, tarefa in enumerate(tarefas):
            print(f"{i}. {tarefa}")


def remover_tarefa():
    print('Opção selecionada para remover tarefa.\n')
    while True:
        visualizar_tarefa()
        if not tarefas:
            break

        try:
            tarefa_remove = int(input('Digite o número da tarefa para remover: '))
            tarefas.pop(tarefa_remove)
            print('Tarefa removida com sucesso!')
        except (ValueError, IndexError):
            print('Erro: Digite um número válido da lista:')

        retorno = input('Deseja remover mais tarefas? [S/N]: ').upper()
        if retorno != 'S':
            break

def main():
    while True:
        print("""
1. Adicionar tarefa 
2. Visualizar tarefas 
3. Remover tarefa 
4. Sair""")
        try:
            opcao = int(input('Escolha uma opção: '))
            if opcao == 1:
                adicionar_tarefa()
            elif opcao == 2:
                visualizar_tarefa()
            elif opcao == 3:
                remover_tarefa()
            elif opcao == 4:
                print('Encerrando programa...')
                break
            else:
                print('Opção invalida! Escolha entre 1 e 4')
        except ValueError:
            print('Erro: Por favor, Digite apenas números')

if __name__ == '__main__':
    main()