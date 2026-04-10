import random

game_title = 'World Raider'
word_bank = []
misplaced_letters = []
incorrect_letters = []
max_number_of_turns = 5
current_turn = 0

with open('words.txt') as word_file:
    for word in word_file:
        word_bank.append(word.rstrip().lower())

word_to_guess = random.choice(word_bank)

print(f'Welcome to {game_title}. You have {max_number_of_turns} to guess a 5 letter long world.')

while current_turn < max_number_of_turns:

    the_guess = input("What is your guess:").lower()
    print(end="\n")

    if not the_guess.isalpha() or len(the_guess) != 5:
        print('Your answer must only be 5 letters long and only contain alpha letters.', end= '\n')
        continue

    else:
        
        for a in range(5):
            if the_guess[a] == word_to_guess[a]:
                print(the_guess[a], end='')
                if the_guess[a] in misplaced_letters:
                    misplaced_letters.remove(the_guess[a])
            elif the_guess[a] in word_to_guess:
                print('_', end='')
                if the_guess[a] not in misplaced_letters:
                    misplaced_letters.append(the_guess[a])
                
            else:
                if the_guess[a] not in incorrect_letters:
                    incorrect_letters.append(the_guess[a])
                print('_', end='')   


    

    print("\n")
    print(f'Misplaced Letters:{misplaced_letters}', end= '\n')
    print(f'Incorrect Letters:{incorrect_letters}')

    current_turn += 1

    if the_guess == word_to_guess:
        print('Congratulations. You Won.')
        break

    if current_turn == max_number_of_turns:
        print('Sorry, you lost. The word was', word_to_guess)
        break

    
