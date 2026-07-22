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
            else:
              print("esse login não existe no sistema\n")
              cadastrar = input("Gostaria de se cadastrar? (Sim/Não) ").strip().lower()
            if cadastrar == "sim":
              cadastrar_usuarios()
            elif cadastrar == "não":
              break
def menu():
  while True:
    print("Digite 1 para fazer login\n")
    print("Digite 2 para se Cadastrar\n")
    print("Digite 3 para sair\n")
    resposta = input("Digite um dos números acima: ")
    if resposta == "1":
      login_usuario()
    elif resposta == "2":
      cadastrar_usuarios()
    elif resposta == "3":
      print("Ok, obrigado!")
      break
    else:
      print("O que você digitou não está na lista, tente novamente!!!")
menu()
