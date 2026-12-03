ARQUIVO_CATALOGO = "catalogo.txt"
ARQUIVO_DURACAO = "musicas.txt"


def questao_1():
    while True:
        print("\n--- MENU PRINCIPAL ---")
        print("1 - Cadastrar")
        print("2 - Listar músicas")
        print("3 - Consultar estatísticas")
        print("4 - Sair")
        op = input("Opção: ").strip()

        if op == "1":
            nome = input("Nome da música: ").strip()
            artista = input("Artista: ").strip()
            with open(ARQUIVO_CATALOGO, "a", encoding="utf-8") as f:
                f.write(f"{nome};{artista}\n")
            print("Música cadastrada!")

        elif op == "2":
            try:
                with open(ARQUIVO_CATALOGO, "r", encoding="utf-8") as f:
                    linhas = f.read().splitlines()
                if not linhas:
                    print("\nNenhuma música cadastrada.")
                else:
                    print("\n--- MÚSICAS ---")
                    for linha in linhas:
                        nome, artista = linha.split(";")
                        print(f"- {nome} ({artista})")
            except FileNotFoundError:
                print("\nNenhuma música cadastrada ainda.")

        elif op == "3":
            try:
                with open(ARQUIVO_CATALOGO, "r", encoding="utf-8") as f:
                    linhas = f.read().splitlines()
                artistas = {linha.split(";")[1] for linha in linhas if ";" in linha}
                print("\n--- ESTATÍSTICAS ---")
                print(f"Total de músicas: {len(linhas)}")
                print(f"Artistas diferentes: {len(artistas)}")
            except FileNotFoundError:
                print("\nSem dados para estatísticas.")

        elif op == "4":
            print("Encerrando o programa... Todas as músicas foram salvas em", ARQUIVO_CATALOGO)
            break

        else:
            print("Opção inválida! Tente novamente.")


def questao_2():
    while True:
        try:
            duracao = int(input("Digite a duração da música em segundos (30 a 900): "))
            if 30 <= duracao <= 900:
                break
            else:
                print("Erro: A duração deve ser entre 30 e 900 segundos.")
        except ValueError:
            print("Erro: Digite um número inteiro válido para a duração.")

    generos = {1: "Rock", 2: "Pop", 3: "Sertanejo", 4: "MPB"}
    while True:
        print("\nGênero musical:")
        print("1. Rock")
        print("2. Pop")
        print("3. Sertanejo")
        print("4. MPB")
        try:
            escolha = int(input("Escolha: "))
            if escolha in generos:
                genero_escolhido = generos[escolha]
                break
            else:
                print("Erro: Opção inexistente. Escolha de 1 a 4.")
        except ValueError:
            print("Erro: Digite apenas o número correspondente ao gênero.")

    with open(ARQUIVO_DURACAO, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{duracao};{genero_escolhido}\n")

    print("Música cadastrada com sucesso!")


def ler_registros():
    registros = []
    try:
        with open(ARQUIVO_DURACAO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if not linha or ";" not in linha:
                    continue
                partes = linha.split(";")
                if len(partes) == 2:
                    try:
                        duracao = int(partes[0])
                        genero = partes[1].strip()
                        if genero:
                            registros.append((duracao, genero))
                    except ValueError:
                        continue
    except FileNotFoundError:
        return []

    return registros


def questao_3():
    musicas = ler_registros()

    if not musicas:
        print("Nenhuma música cadastrada.")
        return

    print("\n===== MÚSICAS CADASTRADAS =====")
    for i, (duracao, genero) in enumerate(musicas, start=1):
        print(f"Música {i} - Duração: {duracao} segundos - Gênero: {genero}")


def questao_4():
    musicas = ler_registros()

    if not musicas:
        print("Nenhuma música cadastrada.")
        return

    total = len(musicas)
    contagem_generos = {"Rock": 0, "Pop": 0, "Sertanejo": 0, "MPB": 0}
    mais_longa = musicas[0]
    mais_curta = musicas[0]

    for duracao, genero in musicas:
        if genero in contagem_generos:
            contagem_generos[genero] += 1

        if duracao > mais_longa[0]:
            mais_longa = (duracao, genero)

        if duracao < mais_curta[0]:
            mais_curta = (duracao, genero)

    print("\n===== ESTATÍSTICAS =====")
    print(f"Total de músicas: {total}")
    print(f"Rock: {contagem_generos['Rock']}")
    print(f"Pop: {contagem_generos['Pop']}")
    print(f"Sertanejo: {contagem_generos['Sertanejo']}")
    print(f"MPB: {contagem_generos['MPB']}")
    print("Música mais longa:")
    print(f"Duração: {mais_longa[0]} segundos")
    print(f"Gênero: {mais_longa[1]}")
    print("Música mais curta:")
    print(f"Duração: {mais_curta[0]} segundos")
    print(f"Gênero: {mais_curta[1]}")


while True:
    print("\n=== QUAL QUESTÃO VOCÊ QUER PUXAR? ===")
    print("1 - Questão 1")
    print("2 - Questão 2")
    print("3 - Questão 3")
    print("4 - Questão 4")
    print("0 - Sair")
    questao = input("Digite o número da questão: ").strip()

    if questao == "1":
        questao_1()
    elif questao == "2":
        questao_2()
    elif questao == "3":
        questao_3()
    elif questao == "4":
        questao_4()
    elif questao == "0":
        print("Saindo...")
        break
    else:
        print("Questão inválida! Digite de 0 a 4.")