import json
ARQUIVO = "dados.json"
def carregar_usuarios():
  try:
    with open(ARQUIVO,"r",encoding="utf-8") as arquivo:
      return json.load(arquivo)
  except(FileNotFoundError,json.JSONDecodeError):
    return []

def salvar_usuarios(usuarios):
  with open(ARQUIVO,"w",encoding="utf-8") as arquivo:
    json.dump(usuarios,arquivo,indent= 4,ensure_ascii= False)

def cadastrar_usuarios():
  usuarios = carregar_usuarios()
  nome = input("\nDigite o seu nome: ").strip().lower()
  email= input ("\nDigite seu email: ").strip().lower()
  senha= input ("\nDigite sua senha: ").strip()
  print("\nCadastro concluido!!!\n")
  escolha = input ("Quer continuar? (Sim/Não):").strip().lower()
  if escolha == "sim":
    print("\nOk, redimensionando para o menu\n")
  email_formatado ={
        "nome": nome,
        "email": email,
        "senha": senha
    }
  usuarios.append(email_formatado)
  salvar_usuarios(usuarios)

def login_usuario():
    with open(ARQUIVO,"r",encoding="utf-8") as arquivo:
      dados = json.load(arquivo)
    nome_login= input("\nDigite seu nome: ").strip().lower()
    email_login= input("\nDigite seu email: ").strip().lower()
    senha_login= input("\nDigite sua senha: ").strip()
    for usuario in dados:
            if usuario["senha"] == senha_login and usuario["email"].lower() == email_login and usuario["nome"].lower() == nome_login:
                print(f"\n[SUCESSO] Login realizado! Usuário validado\n")
                print("Bem-vindo ao sistema")
                break
           
           #Pede para o usuário criar uma senha#
            while True:
                    print("\nAgora vamos criar uma senha para você\n")
                    senha=input("Agora digite uma senha: ")
                    senha2=input("digite novamente sua senha: ")
            
            #Se a Senha for diferente da Senha2 roda#

                    if senha != senha2:
                        print("\nAs senhas não correspondem\n")

           
            #Se as senhas estiverem iguais roda#

                    elif senha == senha2:
                        if os.path.exists("senha.json"):
                            with open("senha.json", "r") as arquivo:
                                try:
                                    lista_senhas = json.load(arquivo)
                                except json.JSONDecodeError:
                                    lista_senhas = []
                    else:
                        lista_senhas = []

                        lista_senhas.append(senha2)
                    with open("senha.json", "w") as arquivo:
                        json.dump(lista_senhas, arquivo)
                    break
##Parte em que vai ficar o código da area de login##
    if conta == "2" or conta == "(2)":
         print("Ok, Vamos fazer seu login\n")


cadastroelogin()