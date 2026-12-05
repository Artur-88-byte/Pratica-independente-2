
def desafio_1_classificar_cliente():
    print("\n--- DESAFIO 1: CLASSIFICAÇÃO DO CLIENTE ---")
    idade = int(input("Idade: "))
    renda = float(input("Renda mensal (R$): "))
    # O slide não define faixas de renda; estes limites são uma hipótese adotada.
    if idade < 18:
        categoria = "Não elegível (menor de idade)"
    elif renda >= 10000:
        categoria = "Diamante"
    elif renda >= 5000:
        categoria = "Ouro"
    elif renda >= 2500:
        categoria = "Prata"
    else:
        categoria = "Bronze"
    print(f"Classificação do cliente: {categoria}")


def desafio_2_menu_calculadora():
    print("\n--- DESAFIO 2: MENU COM 4 OPERAÇÕES ---")
    print("1 - Somar\n2 - Subtrair\n3 - Multiplicar\n4 - Dividir")
    opcao = input("Escolha uma operação: ")
    a = float(input("Primeiro número: "))
    b = float(input("Segundo número: "))
    match opcao:
        case "1": resultado = a + b
        case "2": resultado = a - b
        case "3": resultado = a * b
        case "4":
            if b == 0:
                print("Erro: não é possível dividir por zero.")
                return
            resultado = a / b
        case _:
            print("Opção inválida.")
            return
    print(f"Resultado: {resultado}")


def desafio_3_estatisticas():
    print("\n--- DESAFIO 3: ESTATÍSTICAS DE 5 NÚMEROS ---")
    numeros = []
    for i in range(5):
        numeros.append(float(input(f"Digite o {i + 1}º número: ")))
    soma = sum(numeros)
    print(f"Soma: {soma}")
    print(f"Média: {soma / len(numeros):.2f}")
    print(f"Maior número: {max(numeros)}")
    print(f"Menor número: {min(numeros)}")


def desafio_4_senha_com_bloqueio():
    print("\n--- DESAFIO 4: SISTEMA DE SENHA ---")
    senha_correta = "python123"
    tentativas = 0
    while tentativas < 3:
        senha = input("Digite a senha: ")
        if senha == senha_correta:
            print("Acesso permitido!")
            print(f"Tentativas utilizadas: {tentativas + 1}")
            return
        tentativas += 1
        print(f"Senha incorreta. Tentativas restantes: {3 - tentativas}")
    print("Acesso bloqueado após 3 erros.")


def desafio_bonus_cadastros():
    print("\n--- DESAFIO BÔNUS: CADASTRO DE PESSOAS ---")
    cadastros = []
    quantidade = int(input("Quantos cadastros deseja realizar inicialmente? "))
    for i in range(quantidade):
        print(f"\nCadastro {i + 1}")
        nome = input("Nome: ").strip()
        idade = int(input("Idade: "))
        if idade < 18:
            print("Cadastro não permitido: idade mínima de 18 anos.")
            continue
        print("1 - Aluno\n2 - Professor\n3 - Funcionário")
        tipo = input("Tipo: ")
        match tipo:
            case "1": categoria = "Aluno"
            case "2": categoria = "Professor"
            case "3": categoria = "Funcionário"
            case _:
                print("Categoria inválida; cadastro ignorado.")
                continue
        cadastros.append({"nome": nome, "categoria": categoria})

    while True:
        continuar = input("\nDigite 'sair' para encerrar ou Enter para cadastrar: ").strip().lower()
        if continuar == "sair":
            break
        nome = input("Nome: ").strip()
        idade = int(input("Idade: "))
        if idade < 18:
            print("Cadastro não permitido: idade mínima de 18 anos.")
            continue
        print("1 - Aluno\n2 - Professor\n3 - Funcionário")
        tipo = input("Tipo: ")
        match tipo:
            case "1": categoria = "Aluno"
            case "2": categoria = "Professor"
            case "3": categoria = "Funcionário"
            case _:
                print("Categoria inválida; cadastro ignorado.")
                continue
        cadastros.append({"nome": nome, "categoria": categoria})

    contagem = {"Aluno": 0, "Professor": 0, "Funcionário": 0}
    for cadastro in cadastros:
        contagem[cadastro["categoria"]] += 1
    print("\n--- RELATÓRIO ---")
    print(f"Total de cadastros: {len(cadastros)}")
    for categoria, total in contagem.items():
        print(f"{categoria}: {total}")
    for cadastro in cadastros:
        print(f"- {cadastro['nome']} ({cadastro['categoria']})")


def menu():
    while True:
        print("\n========== ESTRUTURAS DE CONTROLE ==========")
        print("1 - Classificar cliente\n2 - Calculadora\n3 - Estatísticas\n4 - Senha\n5 - Bônus: cadastros\n0 - Sair")
        opcao = input("Escolha: ")
        match opcao:
            case "1": desafio_1_classificar_cliente()
            case "2": desafio_2_menu_calculadora()
            case "3": desafio_3_estatisticas()
            case "4": desafio_4_senha_com_bloqueio()
            case "5": desafio_bonus_cadastros()
            case "0":
                print("Programa encerrado.")
                break
            case _: print("Opção inválida.")


if __name__ == "__main__":
    menu()


# PORTUGOL — ESBOÇO DOS ALGORITMOS
# Desafio 1: leia idade e renda; use se/senao se para classificar.
# Faixas adotadas (o slide não informa limites): Diamante >= 10000;
# Ouro >= 5000; Prata >= 2500; Bronze abaixo de 2500.
# Desafio 2: leia opção e dois números; escolha 1..4; valide divisor diferente de zero.
# Desafio 3: para i de 1 ate 5, leia número, acumule soma e atualize maior/menor;
# media <- soma / 5.
# Desafio 4: enquanto tentativas < 3, leia senha; se correta permita acesso;
# caso contrário incremente tentativas; ao chegar a 3, bloqueie.
# Bônus: valide idade >= 18; escolha categoria 1/2/3; use para nos N cadastros
# e enquanto até digitar "sair"; conte cadastros por categoria e liste nomes.
