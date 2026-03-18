import os 
os.system("cls" if os.name == "nt" else "clear")

vermelho = "\033[31m"
verde = "\033[32m"
reset = "\033[m"

tarefas = []
escolha = ""
tarefas_adicionadas = 0
while True:
    print(f"{"TASK MANAGER":=^30}")
    print("1 - Criar Tarefa")
    print("2 - Listar Tarefas")
    print("3 - Deletar Tarefas")
    print("4 - Editar Tarefas")
    print("5 - Sair")
    print(f"{tarefas_adicionadas} tarefas atuais")
    print("-" * 30)
    escolha = input("Escolha entre uma das opções acima: ")
    if escolha not in ["1", "2", "3", "4", "5"]:
        print(f"{vermelho}Escolha entre uma das opçoes acima{reset}")
    
    if escolha == "1":
        nome = input("Digite o nome da tarefa que você quer criar: ").title()
        if nome.strip():
            tarefas.append(nome)
            print(f"{verde}Tarefa adicionada{reset}")
            tarefas_adicionadas += 1
        else:
            print(f"{vermelho}A tarefa deve possuir algo para ser adicionada!{reset}")
    
    elif escolha == "2":
        if len(tarefas) > 0:
            for i,h in enumerate(tarefas, 1):
                print(f"{i}. {h}")
        else:
            print(f"{vermelho}Nenhuma tarefa foi adicionada.{reset}")
    
    elif escolha == "3":
        try:
            if len(tarefas) > 0:
                deletar = int(input("Digite o número da tarefa que você quer deletar: "))
                deletando = deletar - 1
                if 0 <= deletando < len(tarefas):
                    deletado = tarefas.pop(deletando)
                    print(f"{verde}A tarefa{reset} {deletado}{verde} foi deletada.{reset}")
                    tarefas_adicionadas -= 1
                else:
                    print(f"{vermelho}Tarefa inválida!{reset}")
            else:
                print(f"{vermelho}Sem tarefas para serem excluidas!{reset}")
        except ValueError:
            print(f"{vermelho}APENAS DIGITE NÚMEROS!{reset}")
    
    elif escolha == "4":
        try:
            if len(tarefas) > 0:
                mudar = int(input("Digite o número da tarefa que você quer editar: "))
                nome_mudado = input("Digite a nova tarefa: ").title()
                mudando = mudar - 1
                if 0 <= mudando < len(tarefas):
                    print(f"{verde}A tarefa {reset}{tarefas[mudando]}{verde} foi editada para {reset}{nome_mudado}{verde} com sucesso.{reset}")
                    tarefas[mudando] = nome_mudado
                else:
                    print(f"{vermelho}Tarefa inválida!{reset}")
            else:
                print(f"{vermelho}Sem tarefas para serem editadas!{reset}")
        except ValueError:
            print(f"{vermelho}APENAS DIGITE NÚMEROS!{reset}")
    
    elif escolha == "5":
        opção = input("Você tem certeza que quer sair? [S/N] ").upper().strip()
        if opção not in ["S", "N"]:
            print(f"{vermelho}Opção inválida!{reset}")
        if opção == "S":
            print("👋 Até mais!")
            break
        else:
            continue
