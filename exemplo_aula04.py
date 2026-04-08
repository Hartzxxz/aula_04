idade = int(input('Digite sua idade '))

if idade >= 18:
    print('Vocé é um adulto ')
else:
    print('Vocé não e um adulto')
#---------------------------------------------------------------------

pontos = int(input('informe a sua quantidade de pontos: '))

if pontos >= 100:
    print('Pontuação excelente!!!')
elif pontos >= 50:
    print("Pontuação boa!!!")
elif pontos >= 25:
    print ("Pontuação ruim!!!")
else:
    print("Pratique mais!!!")
#-----------------------------------------------------------------------
 # Operadores AND e OR

usuario = input('Nome: ').lower()
senha = input ('senha: ')
print(usuario)

if usuario == "admin" and senha == '1234':
    print("Login realizado com sucesso:")
else:
    print("Login ou senha incorretos tente novamente:")
