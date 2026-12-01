
from rich import print
    

def cadastrar_funcionario():
    print("=== CADASTRO DE FUNCIONÁRIO ===")

    while True:
        nome = input("Digite o nome: ").strip()
        if any(letra.isdigit() for letra in nome):
            print("[red]ERRO: O nome contém números![/]")
        elif not nome:
            print("[red]ERRO: O nome não pode ficar vazio![/]")
        else:
            break
       

    while True:
        try:
            idade = int(input("Digite a idade: "))
            if idade <= 0 or idade > 150:
                print('[red]ERRO: Idade inválida! Tente novamente![/]')
            else:
                break
        except ValueError:
            print('[red]ERRO: por favor digite um número inteiro válido![/])')

    while True:
        try:
            salario = float(input('Salário: R$'))

            while salario <= 0:
                print('[red]ERRO: Salário não pode ser [0] ou NEGATIVO! Tente novamente[/]')
                salario = float(input('Salário: R$'))

            break
        except ValueError:
            print('[red]ERRO: por favor digite um número válido![/]')


    salario_anual = salario * 12

    print("Departamentos disponíveis:")
    departamento = ["TI", "RH", "Financeiro"]

    for i in range(len(departamento)):
        print(i+1 , "-", departamento[i])

    while True:
        try:
            opcao = int(input('Departamento: '))
            if 1 <= opcao <= len(departamento):
                departamento_escolhido = departamento[opcao-1]
            else:
                print('[red]ERRO: Essa opção não existe![/]')
                continue
            break
        except IndexError:
            print('[red]ERRO: Essa posição não existe. A lista vai de 1 ao 3[/]')
        except ValueError:
            print('[red]ERRO: Por favor, informe o número do departamento correspondente![/]')



    funcionario = {
        "nome": nome,
        "idade": idade,
        "salario": salario_anual,
        "departamento": departamento_escolhido
    }

    print("\n=== DADOS DO FUNCIONÁRIO ===")
    print("Nome:", funcionario["nome"])
    print("Idade:", funcionario["idade"])
    print("Salário anual: R$", funcionario["salario"])
    print("Departamento:", funcionario["departamento"])

    print("Funcionário cadastrado com sucesso!")

    


cadastrar_funcionario()