import json
import os
def cadastroelogin():
    
         
        #Apresentação#

    print("\nOlá seja bem-vindo, para começar precisamos que você crie sua conta\n")
    conta=input("Digite (1) se você ainda não tem uma conta, ou digite (2) se você já tem uma conta: ")
        
        #Indentifica se ele escolheu (1) e roda#
        
    if conta == "1" or conta == "(1)":
            print("\nOk, vamos criar sua conta\n")
        
            while True:
                email1=input ("Digite seu email: ")
                email=input("digite novamente seu email: ")
        
        #Se o usuário digitar email diferentes ou escrever errado ele roda#
        
                if email != email1:
                    print("\nOs emails Não correspondem\n")
       
        #Se eles forem iguais, email e email1 roda#

                elif email == email1:
                    if os.path.exists("email.json"):
                        with open("email.json", "r") as arquivo:
                            try: 
                                lista_emails = json.load(arquivo)
                            except json.JSONDecodeError: # Caso o arquivo esteja vazio
                                lista_emails = []
                else:
                    lista_emails = []

                # 2. Adiciona o novo email e salva
                lista_emails.append(email1)
                with open("email.json", "w") as arquivo:
                    json.dump(lista_emails, arquivo)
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