import random

emojis = {'r':'🪨','p':'📃','s':'✂️'}
choices = ('r', 'p', 's')

while True:
    user_choices = input('Rock, paper, scissor (r,p,s): ').lower()
    if user_choices not in choices:
        print('Invalid input')
        continue

    computer_choice = random.choice(choices)
    print(f'You chose {emojis[user_choices]}')
    print(f'computer chose {emojis[computer_choice]}')

    if user_choices == computer_choice:
        print('Draw')
    elif (
        (user_choices == 'r' and computer_choice == 's') or
        (user_choices == 's' and computer_choice == 'p') or
        (user_choices == 'p' and computer_choice == 'r')):
        print('You win')
    else:
        print('You lose')

    continue_break = input('Do you want to play again? (y/n): ').lower()
    if continue_break == 'n':
        print('Thank you for playing')
        break


