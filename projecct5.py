import random

logo='''

                                                                                                 
88        88                                                                                     
88        88                                                                                     
88        88                                                                                     
88aaaaaaaa88  ,adPPYYba,  8b,dPPYba,    ,adPPYb,d8  88,dPYba,,adPYba,   ,adPPYYba,  8b,dPPYba,   
88""""""""88  ""     `Y8  88P'   `"8a  a8"    `Y88  88P'   "88"    "8a  ""     `Y8  88P'   `"8a  
88        88  ,adPPPPP88  88       88  8b       88  88      88      88  ,adPPPPP88  88       88  
88        88  88,    ,88  88       88  "8a,   ,d88  88      88      88  88,    ,88  88       88  
88        88  `"8bbdP"Y8  88       88   `"YbbdP"Y8  88      88      88  `"8bbdP"Y8  88       88  
                                        aa,    ,88                                               
                                         "Y8bbdP"                                                

'''

from hangman_words import word_list
from hangman_art import stages, logo

lives = 6

print(logo)

chosen_word = random.choice(word_list)
print(chosen_word)

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print("Word to guess: " + placeholder)

game_over = False
correct_letters = []

while not game_over:

    print(f"****************************{lives}/6 LIVES LEFT****************************")
    guess = input("Guess a letter: ").lower()
    if guess in correct_letters:
         print(f"You've already guessed {guess}")

    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    print("Word to guess: " + display)

    if guess not in chosen_word:
        lives -= 1
        print(f"You guessed {guess}, that's not in the word. You lose a life.")

        if lives == 0:
            game_over = True

            print(f"***********************IT WAS {chosen_word}! YOU LOSE**********************")

    if "_" not in display:
        game_over = True
        print("****************************YOU WIN****************************")

    print(stages[lives])
