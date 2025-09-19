def adicionar_tarefa(tarefas, nome_tarefa):
    tarefa = {"tarefa": nome_tarefa, "completada": False}
    tarefas.append(tarefa)
    print(f"Tarefa '{nome_tarefa}' adicionada com sucesso.")
    return

def ver_tarefas(tarefas):
    print("\n Lista de tarefas:")
    for indice, tarefa in enumerate(tarefas, start=1):
        status = "✓" if tarefa["completada"] else " "
        nome_tarefa = tarefa["tarefa"]
        print(f"{indice}. [{status}] {nome_tarefa}")

def atualizar_nome_tarefa(tarefas, indice_tarefa, novo_nome_tarefa):
    indice_tarefa = int(indice_tarefa) - 1  # Ajusta para índice baseado em zero
    if indice_tarefa >= 0 and indice_tarefa < len(tarefas):
        tarefas[indice_tarefa]["tarefa"] = novo_nome_tarefa
        print(f"Tarefa {indice_tarefa} atualizada para '{novo_nome_tarefa}'")
    else:
        print("Índice de tarefa inválido.")
    return

def completar_tarefa(tarefas, indice_tarefa):
    indice_tarefa = int(indice_tarefa) - 1  # Ajusta para índice baseado em zero
    if indice_tarefa >= 0 and indice_tarefa < len(tarefas):
        tarefas[indice_tarefa]["completada"] = True
        print(f"Tarefa {indice_tarefa} marcada como completada.")
    else:
        print("Índice de tarefa inválido.")
    return

def deletar_tarefas_completadas(tarefas):
    for tarefa in tarefas:
        if tarefa["completada"]:
            tarefas.remove(tarefa)
    print("Tarefas completadas deletadas.")
    return

tarefas = []

while True:
    print("\n Menu Gerenciador de Tarefas")
    print("1. Adicionar Tarefa")
    print("2. Ver Tarefas")
    print("3. Atualizar Tarefa")
    print("4. Completar Tarefa")
    print("5. Deletar Tarefas Completadas")
    print("6. Sair")
    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        nome_tarefa = input("Digite o nome da tarefa: ")
        adicionar_tarefa(tarefas, nome_tarefa)
    elif escolha == "2":
        ver_tarefas(tarefas)
    elif escolha == "3":
        ver_tarefas(tarefas)
        indice_tarefa = input("Digite o número da tarefa que deseja atualizar: ")
        novo_nome = input("Digite o novo nome da tarefa: ")
        atualizar_nome_tarefa(tarefas,indice_tarefa,novo_nome)
    elif escolha == "4":
        ver_tarefas(tarefas)
        indice_tarefa = input("Digite o número da tarefa que deseja completar: ")
        completar_tarefa(tarefas,indice_tarefa)
        ver_tarefas(tarefas)
    elif escolha == "5":
        deletar_tarefas_completadas(tarefas)
        ver_tarefas(tarefas)
    elif escolha == "6":
        break

print("Encerrando o Gerenciador de Tarefas.")