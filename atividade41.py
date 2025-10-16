# Validação de Login com While
# Permita que o usuário tente fazer login até digitar a senha correta ("1234"). Mostre uma mensagem de erro a cada tentativa incorreta.
senha= 1234
senhadigitada= int(input("digite aqui a senha correta: "))
while senhadigitada !=senha:
    senhadigitada= int(input("senha inocorreta, tente novamente: "))
else:
    print("senha correta.")
