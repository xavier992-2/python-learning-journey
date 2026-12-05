import time
print('Improved Calculator')
loop = 0
while True:
    while True:
        print('Enter the first number')
        try:
            firstNumber = float(input(''))
        except ValueError:
            time.sleep(0.5)
            print('That is not a valid number!')
            time.sleep(0.5)
        else:
            break
    answer = any
    time.sleep(0.5)
    while True:
        print('Now enter the second number')
        try:
            secondNumber = float(input(''))
        except ValueError:
            time.sleep(0.5)
            print('That is not a valid number bro')
            time.sleep(0.5)
        else:
            break            
    time.sleep(0.5)
    while True:
        if loop == 0:
            print('Finally, enter the operation!')
        if loop > 0:
            print('Enter the operation.')
        time.sleep(0.5)
        print('Available operations:')
        time.sleep(0.5)
        print('*Addition')
        time.sleep(0.5)
        print('*Subtraction')
        time.sleep(0.5)
        print('*Division')
        time.sleep(0.5)
        print('*Multiplication')
        time.sleep(0.5)
        operation = input()
        if operation == 'Addition':
            answer = firstNumber + secondNumber
            print(answer)
            break
        elif operation == 'Subtraction':
            answer = firstNumber - secondNumber
            print(answer)
            break
        elif operation == 'Division':
            try:
                answer = firstNumber / secondNumber
                print(answer)
                break
            except ZeroDivisionError:
                print('You cannot divide by zero!')
        elif operation == 'Multiplication':
            answer = firstNumber * secondNumber
            print(answer)
            break
        else:
            print('That is not an operation...')
            loop += 1
            time.sleep(1)
    time.sleep(3)
    print('Restarting the program')
    time.sleep(1)
                    
## Project made on 11/09/2026
