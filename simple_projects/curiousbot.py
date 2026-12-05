import time
import random

attempts = 0
name = input("What's your name? ")
time.sleep(1)
print('hmm', name)
time.sleep(2)
print("that's a cool name", name)
time.sleep(3)
print('Do you want me to rate your name?')
rating = random.randint(1, 10)
time.sleep(2.5)
while True:
    answer = input('Yes or No? ➝   ')
    if answer.lower() == 'yes':
        time.sleep(2)
        print('Okk!! Let me think...')
        time.sleep(3)
        print('...')
        time.sleep(3)
        print("I'd say your name is a", rating, "out of 10")
        time.sleep(2)
        break
    elif answer.lower() == 'no':
        time.sleep(2)
        print('Oh, ok.')
        time.sleep(1)
        print('We can stop here then..')
        time.sleep(1)
        exit()
    else:
        print('What the hell did you just type LMAO you gotta type it properly brochacho.. "Yes" or "No"!')
        time.sleep(5)
        print("Let's try again..")
if rating in (6, 7):
    print("Come on, it's not that bad! LMAO")
    time.sleep(2)
    print("If it had my last name on it, it'd be a 10 🙈")
    time.sleep(2)
elif rating in (1, 2, 3, 4, 5):
    print("I don't know.. there's something about these letters that bothers me")
    time.sleep(3)
    print('...')
    time.sleep(2)
    print("But don't worry! It's not your fault.")
    time.sleep(5)
    print("We'll talk later, or whenever you run the program again and rewatch this conversation XD")
    time.sleep(3)
    print('byeeee')
    time.sleep(10)
    exit()
else:
    print("The letters flow really well, it's a genuinely great name")
    time.sleep(3)
    print('I wish I had a name like that, unfortunately my name is curiousbot.py D:')
    time.sleep(2)
    print("Who gave you that name? Your mom, your dad, or you don't know?")
    time.sleep(2)
    while True:
        answer2 = input('Mom, Dad, or "I don\'t know"? ➝   ')
        if answer2.lower() == 'mom':
            time.sleep(2)
            print('W mom')
            break
        elif answer2.lower() == "i don't know":
            time.sleep(2)
            print("Chill, we're uncertain about a lot of things in life.. and that's okay I guess.")
            break
        elif answer2.lower() == "dad":
            print('W dad')
            break
        else:
            if attempts == 0:
                print('I didn\'t quite get that, my reading skills are pretty limited, type it properly: "Mom", "Dad", or "I don\'t know".')
                attempts += 1
                time.sleep(4)
                print("Hold on, I'll rewind time so we can try again :D")
                time.sleep(1)
            elif attempts > 5:
                time.sleep(2)
                print('I give up.')
                exit()
            elif attempts > 1:
                time.sleep(1)
                print('...')
                attempts += 1
                time.sleep(1)
            elif attempts > 0:
                print('I already told you I suck at reading dude, type it properly.')
                attempts += 1
                time.sleep(3)
                print("Let's rewind time again.")
                time.sleep(2)
    time.sleep(3)
    print('Ok, the program ends here, just restart it if you want to go again, bye! beep boop')
    time.sleep(10)
    exit()

## Project made on 10/24/2026
## Improved on 11/23/2026
## Changes made: Added the option to say "I don't know" to the question "Who gave you that name? Your mom or your dad?".
##               Also added a few conditions in case the user types something the program doesn't understand.
