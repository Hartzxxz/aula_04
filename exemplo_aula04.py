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


# Exemplo IFs--------------------------------------------------------------

nota = 10
if nota >= 9:
 print ('A')
elif nota >= 7:
    print ("B")
elif nota >= 5:
    print ('C')
elif nota >= 3:
    print ('D')
else:
    print('E')


#------------------------------------------------------------------------------------


nota = 10
if nota >= 9:
 print ('A')
if nota >= 7:
    print ("B")
if nota >= 5:
    print ('C')
if nota >= 3:
    print ('D')
else:
    print('E')

# Ifs aninhados

nota = float(input ('Insira a nota: '))
frequencia = float (input('Informe a frequéncia: '))

if nota >= 7:
    # Aprovado por nota, mas precisa checar a frequencia
    if frequencia >= 75:
        print('aluno aprovado por Nota e frequencia')
    else:
        print('Reprovado por frequencia baixa')
        
    

else:
     print('Reprovado por falta de nota. ') 
   



    