import random
while True:
    random_number = random.randint(1, 100)
    attempts = 0
    print('Guess the number from 1 to 100') 
    while True:
        try:
            guess = int(input('Your guess: '))
        except ValueError:
            print('Please enter a valid number!')
            continue
        attempts += 1
        if guess > 100:
            print('Please enter a number from 1 to 100!!')
        elif guess > random_number:
            print('Lower than that...')
        elif guess < random_number:
            print('Higher than that...')
        else:
            if attempts == 1:
                print('You got it! The number was', random_number, 'and you got it on your first try!')
            else:
                print('You got it! The number was', random_number, 'and you got it in', attempts, 'attempts.')
            break   
    print('Do you want to play again?')
    try_again = input('Yes or No? ')
    if try_again.lower() in ('no', 'n'):
        break
        
## Project created on 11/05/2026
## Improved on 12/01/2026 > Added a try/except block in case the user types something other than a number, and another condition in case they enter a number greater than 100.
