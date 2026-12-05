import time
import random
tentativas = 0
nome = input("Qual seu nome? ")
time.sleep(1)
print('hmm', nome)
time.sleep(2)
print('é um nome legal', nome)
time.sleep(3)
print('Você quer que eu avalie seu nome?')
nota = random.randint(1, 10)
time.sleep(2.5)
while True:
    resposta = input('Sim ou Não? ➝   ')
    if resposta.lower() == 'sim':
        time.sleep(2)
        print('Okk!! Deixa eu pensar...')
        time.sleep(3)
        print('...')
        time.sleep(3)
        print('Eu diria que seu nome é nota', nota)
        time.sleep(2)
        break
    elif resposta.lower() == 'não':
        time.sleep(2)
        print('Ah, ok.')
        time.sleep(1)
        print('Podemos parar por aqui então..')
        time.sleep(1)
        exit()
    else:
        print('Que porra e essa que você escreveu KKKKKKKKK tem que ser certinho brochacho.. "Sim" ou "Não"!')
        time.sleep(5)
        print('Vamos tentar denovo..')
if nota in (6, 7):
    print('Ah, vai, não é tão ruim assim! KKKKKKK')
    time.sleep(2)
    print('Se tivesse meu sobrenome ai seria 10 🙈')
    time.sleep(2)
elif nota in (1, 2, 3, 4, 5):
    print('Não sei.. tem algo nessas letras que me incomoda')
    time.sleep(3)
    print('...')
    time.sleep(2)
    print('Mas não se preocupe! Não é culpa sua.')
    time.sleep(5)
    print('A gente se fala mais tarde, ou quando você rodar o programa denovo e rever essa conversa XD')
    time.sleep(3)
    print('tchaauu')
    time.sleep(10)
    exit()
else:
    print('As letras são harmônicas, é um nome muito bom mesmo')
    time.sleep(3)
    print('Eu queria ter um nome assim, infelizmente meu nome é robocurioso.py D:')
    time.sleep(2)
    print('Quem te deu esse nome? Sua mãe, seu pai ou você não sabe?')
    time.sleep(2)
    while True:
        resposta2 = input('Mãe, Pai ou "Não sei"? ➝   ')
        if resposta2.lower() == 'mãe':
            time.sleep(2)
            print('W mãe')
            break
        elif resposta2.lower() == 'não sei':
            time.sleep(2)
            print('Suave, a gente é incerto sobre muitas coisas na vida.. e ta tudo bem eu acho.')
            break
        elif resposta2.lower() == "pai":
            print('W pai')
            break
        else:
            if tentativas == 0:
                print('Eu não entendi muito bem, sou bem limitado quanto a leitura, escreve certinho "Mãe", "Pai" ou "Não sei".')
                tentativas += 1
                time.sleep(4)
                print('Calma, vou voltar no tempo pra gente tentar denovo :D')
                time.sleep(1)
            elif tentativas > 5:
                time.sleep(2)
                print('Desisto.')
                exit()
            elif tentativas > 1:
                time.sleep(1)
                print('...')
                tentativas += 1
                time.sleep(1)
            elif tentativas > 0:
                print('Eu já te disse que sou ruim de leitura cara, escreve certinho.')
                tentativas += 1
                time.sleep(3)
                print('Vamos voltar no tempo denovo.')
                time.sleep(2)
    time.sleep(3)
    print('Ok, o programa acabou por aqui, só reiniciar se quiser denovo, tchau! bip bip')
    time.sleep(10)
    exit()
    
## Projeto feito em 24/10/2026
## Melhorado em 23/11/2026
## Alterações feitas: Adicionei a opção de dizer "Não sei" na pergunta "Quem te deu esse nome? Sua mãe ou seu pai?".
##                    Também adicionei algumas condições caso o usuário escreva algo que o programa não entende.