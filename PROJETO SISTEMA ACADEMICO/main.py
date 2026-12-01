from imports import sleep
import listas as l
import variaveis as var

# Listas para armazenar os dados

# Função principal
def main():

    while True:

        mostrar_menu()

        opcao = input("Escolha uma opção: ")

        if opcao == "1" and var.controle_cadastro == 0:
            cadastrar_estudante()
            var.controle_ordem += 1

        elif opcao == "1" and var.controle_cadastro == 1:
            print("\nO cadastro do aluno já foi feito.")

        elif opcao == "2" and var.controle_ordem == 0:
            print("\nEfetue o cadastro do estudante antes de prosseguir!")
        
        elif opcao == "2" and var.controle_ordem == 1:
            cadastrar_disciplina()

        elif opcao == "3" and var.controle_ordem == 0:
            print("\nEfetue o cadastro do estudante antes de prosseguir!")
        elif opcao == "3" and var.controle_ordem == 1:
            listar_estudantes()

        elif opcao == "4" and var.controle_ordem == 0:
            print("\nEfetue o cadastro do estudante antes de prosseguir!")
        elif opcao == "4" and var.controle_ordem == 1:
            listar_disciplinas()

        elif opcao == "5" and var.controle_ordem == 0:
            print("\nEfetue o cadastro do estudante antes de prosseguir!")
        elif opcao == "5" and var.controle_ordem == 1 and var.controle_cadastro_disciplina == 0:
            print("\nEfetue o cadastro das disciplinas antes de prosseguir!")
        elif opcao == "5" and var.controle_ordem == 1 and var.controle_cadastro_disciplina >= 1:
            adicionar_notas()

        elif opcao == "6" and var.controle_ordem == 0:
            print("\nEfetue o cadastro do estudante antes de prosseguir!")
        elif opcao == "6" and var.controle_ordem == 1 and var.controle_cadastro_disciplina == 0:
            print("\nEfetue o cadastro das disciplinas antes de prosseguir!")
        elif opcao == "6" and len(l.Lista_com_notas) < 5:
            print('\nAcaba de adicionar todas as notas para salvar as informações')
        elif len(l.Lista_com_notas) == 5:
            salvar_info()
            

        elif opcao == "0":
            print("\nEncerrando o programa...")
            break

        else:
            print("\nOpção inválida!")




# Função que apresenta o menu
def mostrar_menu():

    sleep(1)

    print("\n=== MENU DE NOTAS ===")
    print("1 - Cadastrar Estudante")
    print("2 - Cadastrar Disciplina")
    print("3 - Informações do Estudante")
    print("4 - Listar Disciplinas")
    print("5 - Adicionar Notas")
    print("6 - Salvar informações e notas na máquina")
    print("0 - Sair")

    if len(l.Lista_com_notas) == 5:
        print("\nTodas suas notas já foram lançadas. Sua situação final já está nas informações do estudante.\n")




# Função para cadastrar estudante
def cadastrar_estudante():

    nome = input("\nNome do estudante: ")

    matricula = input("\nMátricula do estudante: ")
    while len(matricula) != 13:
        print("\nErro! A matrícula deve possuir 13 caracteres")
        matricula = input("\nMátricula do estudante: ")

    var.curso = input(f'\nTIPI | MA | EDF | ADM\nCurso do estudante: ')

    while var.curso not in l.Lista_cursos:
        print("\nErro! Selecione um curso válido.")
        var.curso = input(f'\nTIPI | MA | EDF | ADM\nCurso do estudante: ')

    if var.curso == "TIPI":
        turma = input("\nM08 | M10 | M13 | M15\nTurma do estudante: ") 
        while turma not in l.Turmas_info:
            print("\nErro! Selecione um curso válido.")
            turma = input("\nM08 | M10 | M13 | M15\nTurma do estudante: ") 
            
    elif var.curso == "MA":
        turma = input("\nM11 | M14 | M16 | M17\nTurma do estudante: ") 
        while turma not in l.Turmas_ma:
            print("\nErro! Selecione um curso válido.")
            turma = input("\nM11 | M14 | M16 | M17\nTurma do estudante: ") 

    elif var.curso == "EDF":
        turma = input("\nM05 | M06 | M09 | M12\nTurma do estudante: ") 
        while turma not in l.Turmas_edf:
            print("\nErro! Selecione um curso válido.")
            turma = input("\nM05 | M06 | M09 | M12\nTurma do estudante: ")

    elif var.curso == "ADM":
        turma = input("\nM01 | M02 | M03 | M04\nTurma do estudante: ") 
        while turma not in l.Turmas_adm:
            print("\nErro! Selecione um curso válido.")
            turma = input("\nM05 | M06 | M09 | M12\nTurma do estudante: ")


    ano = int(input("\nAno de ingresso do aluno: "))
    while (ano > 2026 and turma in l.Turmas1) or (ano > 2025 and turma in l.Turmas2) or (ano > 2024 and turma in l.Turmas3) or (ano > 2023 and turma in l.Turmas4):
        print("\nErro! Seu ano de ingresso nao corresponde com sua turma")
        ano = int(input("\nAno de ingresso do aluno: "))

        
    l.Lista_estudantes.append(f'{nome} | {matricula} | {var.curso} | {turma} | Ano de ingresso: {ano}')

    var.controle_cadastro += 1

    print("\nEstudante cadastrado!")
    



# Função para cadastrar disciplina
def cadastrar_disciplina():
    if var.contador_disciplinas < 5:
        nome = input("\nNome da disciplina: ").upper()
        if var.curso == "TIPI":
            while nome in l.Lista_disciplinas:
                print("\nErro! Essa disciplina ja foi cadastrada!")
                return

            while nome not in l.Mat_info:
                print("\nErro! Digite uma matéria existente no sistema")
                return
                

        elif var.curso == "MA":
            while nome in l.Lista_disciplinas:
                print("\nErro! Essa disciplina ja foi cadastrada!")
                return
            while nome not in l.Mat_ma:
                print("\nErro! Digite uma matéria existente no sistema")
                return
                

        elif var.curso == "EDF":
            while nome in l.Lista_disciplinas:
                print("\nErro! Essa disciplina ja foi cadastrada!")
                return
            while nome not in l.Mat_edf:
                print("\nErro! Digite uma matéria existente no sistema")
                return
                

        elif var.curso == "ADM":
                while nome in l.Lista_disciplinas:
                    print("\nErro! Essa disciplina ja foi cadastrada!")
                    return
                while nome not in l.Mat_adm:
                    print("\nErro! Digite uma matéria existente no sistema")
                    return

        l.Lista_disciplinas.append(nome)
        var.contador_disciplinas += 1
        var.controle_cadastro_disciplina += 1

        print("\nDisciplina cadastrada!")

    else:
        print("\nO número máximo de disciplinas cadastradas já foi atingido.")
        return

                    






# Função para listar estudantes
def listar_estudantes():

    sleep(1)

    print("\n=== CADASTRO DO ESTUDANTE ===")


    for estudante in l.Lista_estudantes:
        if len(l.Lista_com_notas) == 5:
            if var.contador_dps == 0:
                print(f'{estudante} | Passou de ano direto')
            elif var.contador_dps > 0 and var.contador_dps < 3:
                print(f'{estudante} | Passou de ano com dependência')
            elif var.contador_dps > 2:
                print(f'{estudante} | Retido') 

        elif len(l.Lista_com_notas) < 5:
            for estudante in l.Lista_estudantes:
                print(estudante)


# Função para listar disciplinas
def listar_disciplinas():

    sleep(1)

    print("\n=== DISCIPLINAS ===")

    for disciplina in l.Lista_disciplinas:
        print(disciplina)





#Função para adicionar notas
def adicionar_notas():

    if len(l.Lista_com_notas) == len(l.Lista_disciplinas):
        print("\nTodas as matérias já possuem nota!")
        return

    print("\n=== DISCIPLINAS ===")
    
    for disciplina in l.Lista_disciplinas:
        print(disciplina)

    disciplina = input("\nSelecione uma disciplina: ").upper()

    while disciplina in l.Lista_com_notas:
        print("\nErro! Essa disicplina ja possui nota registrada")
        return

    while disciplina not in l.Lista_disciplinas:
        print("\nErro! Selecione uma discplina cadastrada ")

        return

    nota = float(input("\nInforme sua nota: "))
    while nota > 10 or nota < 0:
        print("\nErro! A nota deve ser um valor entre 0 e 10")
        nota = float(input("\nInforme sua nota: "))

    
    indice = l.Lista_disciplinas.index(disciplina)
     
    if nota == 10:
        l.Lista_disciplinas[indice] = f'{disciplina} | {nota} | Aprovado com distinção'
    elif nota >= 6 and nota < 10:
        l.Lista_disciplinas[indice] = f'{disciplina} | {nota} | Aprovado'
    else:
        l.Lista_disciplinas[indice] = f'{disciplina} | {nota} | Reprovado'
        var.contador_dps += 1

    l.Lista_com_notas.append(disciplina)



def salvar_info():
  if var.contador_dps == 0:
    situacao_final = "Passou de ano direto"
  elif var.contador_dps < 3:
    situacao_final = "Passou de ano com dependência"
  else:
    situacao_final = "Retido"

  with open("Registro acadêmico.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("=== ESTUDANTE ===\n")
    for estudante in l.Lista_estudantes:
      arquivo.write(f"{estudante}\n")

    arquivo.write(f"\nSituação final: {situacao_final}\n")

    arquivo.write("\n=== DISCIPLINAS E NOTAS ===\n")
    for item in l.Lista_disciplinas:
      arquivo.write(f"{item}\n")

  print("\nRegistro salvo.")



    

# Inicia o programa
main()