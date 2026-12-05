import random
while True:
    numeroAleatorio = random.randint(1, 100)
    tentativas = 0
    print('Acerte o número de 1 á 100')
    while True:
        try:
            resposta = int(input('Sua resposta: '))
        except ValueError:
            print('Digite um número!')
            continue
        tentativas += 1
        if resposta > 100:
            print('Digite um número de 1 á 100!!')
        elif resposta > numeroAleatorio:
            print('Menor do que isso...')
        elif resposta < numeroAleatorio:
            print('Maior do que isso...')

        else:
            if tentativas == 1:
                print('Acertou!, o numero era', numeroAleatorio, 'e você conseguiu de primeira!')
            else:
                print('Acertou!, o numero era', numeroAleatorio, 'e você conseguiu em', tentativas, 'tentativas')
            break
    print('Quer jogar denovo?')
    tryagain = input('Sim ou Não?  ')
    if tryagain.lower() in ('não', 'nao'):
        break
    
    
## Projeto feito em 05/11/2026
## Melhorado em 01/12/2026 > Adicionei um try/except pra caso o usuário digite algo sem ser um número e mais uma condição para caso ele digite um número maior que 100.