from ascii import words, HANGMANPICS, ascii_art
import random
import os

def hangman():

    def replay():
        replay = input("Would you like to play again? Type: Yes or No ").lower()
        if replay == "yes":
            os.system('cls')
            hangman()

    print(ascii_art)
    print("Welcome to the Hangman Game!")
    word_list = []
    word_selected = random.choice(words)

    for letter in word_selected:
        word_list.append(letter)
        word_list[len(word_list)-1] = "_"

    number_of_lifes = 0
    game_over = False

    while number_of_lifes < 7:
        if "_" not in word_list:
            game_over = True
            print(f"Well done!! - You guessed the correct word: '{word_selected.upper()}'")
            replay()
        print(word_list)
        user_guess = input("Guess a letter: ").lower()
        if not user_guess.isalpha() or len(user_guess) != 1:
            print("***Please enter a single alphabetical letter***")
        else:
            if user_guess in word_selected:
                if user_guess in word_list:
                    print(f"You already provided the '{user_guess}' letter, try a different one!")
                else:
                    for index, guess in enumerate(word_selected):
                        if guess == user_guess:
                            print("Your guess is correct!")
                            word_list[index] = user_guess
            else:
                print("Your guess is incorrect & you lose 1 life")
                print(HANGMANPICS[number_of_lifes])
                number_of_lifes += 1

            print(f"Remaining oportunities: {7 - number_of_lifes}")

    print("Game Over - You ran out life, you lose!!")
    print(f"The correct word is: {word_selected.title()}")
    replay()

hangman()