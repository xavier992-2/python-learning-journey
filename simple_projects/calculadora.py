import time
print('Calculadora Melhorada')
loop = 0
while True:
    while True:
        print('Digite o primeiro número')
        try:
            firstNumber = float(input(''))
        except ValueError:
            time.sleep(0.5)
            print('Isso não é um número válido!')
            time.sleep(0.5)
        else:
            break
    resposta = any
    time.sleep(0.5)
    while True:
        print('Agora digite o segundo numero')
        try:
            secondNumber = float(input(''))
        except ValueError:
            time.sleep(0.5)
            print('Isso não é um numero válido irmão')
            time.sleep(0.5)
        else:
            break            
    time.sleep(0.5)
    while True:
        if loop == 0:
            print('Por fim, digite a operação!')
        if loop > 0:
            print('Digite a operação.')
        time.sleep(0.5)
        print('Operações disponíveis:')
        time.sleep(0.5)
        print('*Adição')
        time.sleep(0.5)
        print('*Subtração')
        time.sleep(0.5)
        print('*Divisão')
        time.sleep(0.5)
        print('*Multiplicação')
        time.sleep(0.5)
        operation = input()
        if operation == 'Adição':
            resposta = firstNumber + secondNumber
            print(resposta)
            break
        elif operation == 'Subtração':
            resposta = firstNumber - secondNumber
            print(resposta)
            break
        elif operation == 'Divisão':
            try:
                resposta = firstNumber / secondNumber
                print(resposta)
                break
            except ZeroDivisionError:
                print('Você não pode dividir por zero!')
        elif operation == 'Multiplicação':
            resposta = firstNumber * secondNumber
            print(resposta)
            break
        else:
            print('Isso não é uma operação...')
            loop += 1
            time.sleep(1)
    time.sleep(3)
    print('Reiniciando o programa')
    time.sleep(1)
                    
## Projeto feito em 09/11/2026