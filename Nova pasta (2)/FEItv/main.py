def ler_arquivo(nome):
    try:
        with open(nome, "r") as f:
            return f.readlines()
    except FileNotFoundError:
        return []

def escrever_arquivo(nome, linhas):
    with open(nome, "w") as f:
        for linha in linhas:
            f.write(linha + "\n")

def cadastrar_usuario():
    nome = input("Digite o nome: ")
    senha = input("Digite a senha: ")

    with open("usuarios.txt", "a") as f:
        f.write(f"{nome};{senha}\n")

    print("Usuário cadastrado!")

def fazer_login():
    nome = input("Nome: ")
    senha = input("Senha: ")

    usuarios = ler_arquivo("usuarios.txt")

    for linha in usuarios:
        dados = linha.strip().split(";")
        if len(dados) == 2:
            if dados[0] == nome and dados[1] == senha:
                print("Login realizado!")
                return nome

    print("Login inválido!")
    return None

def listar_videos():
    print("\n--- VÍDEOS ---")
    videos = ler_arquivo("videos.txt")

    if not videos:
        print("Nenhum vídeo cadastrado")
    else:
         for linha in videos:
            id, nome, desc, curtidas = linha.strip().split(";")
            print(f"[{id}] {nome}")
            print(f"Descrição: {desc}")
            print(f"Curtidas: {curtidas}")
            print("-" * 30)

    input("Pressione ENTER para voltar ao menu...")

def buscar_video():
    id_busca = input("Digite o ID do vídeo: ")
    videos = ler_arquivo("videos.txt")

    encontrado = False
    
    for linha in videos:
        id, nome, desc, curtidas = linha.strip().split(";")

        if id == id_busca:
            print("\n===== VÍDEO ENCONTRADO =====")
            print(f"Nome: {nome}")
            print(f"Descrição: {desc}")
            print(f"Curtidas: {curtidas}")
            encontrado = True
            break

    if not encontrado:
        print("Vídeo não encontrado")

    input("Pressione ENTER para voltar...")

def atualizar_curtidas(id_video, tipo):
    videos = ler_arquivo("videos.txt")
    novas_linhas = []

    for linha in videos:
        dados = linha.strip().split(";")

        if dados[0] == id_video:
            curtidas = int(dados[3])

            if tipo == "curtir":
                curtidas += 1
            elif tipo == "descurtir" and curtidas > 0:
                curtidas -= 1

            dados[3] = str(curtidas)

        novas_linhas.append(";".join(dados))

    escrever_arquivo("videos.txt", novas_linhas)

def curtir_video():
    id_video = input("ID do vídeo: ")
    atualizar_curtidas(id_video, "curtir")
    print("Curtido!")

def descurtir_video():
    id_video = input("ID do vídeo: ")
    atualizar_curtidas(id_video, "descurtir")
    print("Descurtido!")

def criar_lista(usuario):
    nome_lista = input("Nome da lista: ")

    with open("favoritos.txt", "a") as f:
        f.write(f"{usuario};{nome_lista};\n")

    print("Lista criada!")

def ver_listas(usuario):
    print("\n--- SUAS LISTAS ---")

    listas = ler_arquivo("favoritos.txt")
    encontrou = False

    for linha in listas:
        dados = linha.strip().split(";")

        if len(dados) == 3:
            u, nome_lista, vids = dados

            if u == usuario:
                print(f"\nLista: {nome_lista}")
                print(f"Vídeos: {vids if vids else 'Nenhum'}")
                print("-" * 30)
                encontrou = True

    if not encontrou:
        print("Você ainda não tem listas criadas.")

    input("\nPressione ENTER para voltar...")

def adicionar_favorito(usuario):
    nome_lista = input("Nome da lista: ")
    id_video = input("ID do vídeo: ")

    listas = ler_arquivo("favoritos.txt")
    novas_linhas = []
    encontrou = False

    for linha in listas:
        u, lista, vids = linha.strip().split(";")

        if u == usuario and lista == nome_lista:
            if vids:
                vids += "," + id_video
            else:
                vids = id_video
            encontrou = True

        novas_linhas.append(f"{u};{lista};{vids}")

    if encontrou:
        escrever_arquivo("favoritos.txt", novas_linhas)
        print("Adicionado aos favoritos!")
    else:
        print("Lista não encontrada!")

def remover_favorito(usuario):
    nome_lista = input("Nome da lista: ")
    id_video = input("ID do vídeo: ")

    listas = ler_arquivo("favoritos.txt")
    novas_linhas = []

    for linha in listas:
        u, lista, vids = linha.strip().split(";")

        if u == usuario and lista == nome_lista:
            lista_videos = vids.split(",") if vids else []

            if id_video in lista_videos:
                lista_videos.remove(id_video)

            vids = ",".join(lista_videos)

        novas_linhas.append(f"{u};{lista};{vids}")

    escrever_arquivo("favoritos.txt", novas_linhas)
    print("Removido!")

def excluir_lista(usuario):
    nome_lista = input("Nome da lista: ")
    listas = ler_arquivo("favoritos.txt")

    novas_linhas = []

    for linha in listas:
        u, lista, vids = linha.strip().split(";")

        if not (u == usuario and lista == nome_lista):
            novas_linhas.append(linha.strip())

    escrever_arquivo("favoritos.txt", novas_linhas)
    print("Lista excluída!")

def menu_usuario(usuario):
    while True:
        print("\n--- MENU ---")
        print("1 - Listar vídeos")
        print("2 - Buscar vídeo")
        print("3 - Curtir vídeo")
        print("4 - Descurtir vídeo")
        print("5 - Criar lista")
        print("6 - Ver listas")
        print("7 - Adicionar favorito")
        print("8 - Remover favorito")
        print("9 - Excluir lista")
        print("0 - Logout")

        op = input("Escolha: ")

        if op == "1":
            listar_videos()
        elif op == "2":
            buscar_video()
        elif op == "3":
            curtir_video()
        elif op == "4":
            descurtir_video()
        elif op == "5":
            criar_lista(usuario)
        elif op == "6":
            ver_listas(usuario)
        elif op == "7":
            adicionar_favorito(usuario)
        elif op == "8":
            remover_favorito(usuario)
        elif op == "9":
            excluir_lista(usuario)
        elif op == "0":
            break

# -------- MENU PRINCIPAL --------
def menu_principal():
    while True:
        print("\n===== FEItv =====")
        print("1 - Cadastrar")
        print("2 - Login")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1":
            cadastrar_usuario()
        elif op == "2":
            usuario = fazer_login()
            if usuario:
                menu_usuario(usuario)
        elif op == "0":
            print("Encerrando...")
            break

menu_principal()