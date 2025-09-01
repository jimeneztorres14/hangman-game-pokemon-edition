from ascii import pokemon_list, HANGMANPICS, ascii_art, pokemon_captured
import random
import os

def hangman():
    """
    Runs a single round of Pokémon Hangman.
    The player tries to guess the Pokémon’s name before running out of lives.
    """

    def replay():
        """
        Ask the user if they want to play again.
        """
        replay = input("\nWould you like to try catching another Pokémon? (Yes/No) ").lower()
        if replay == "yes":
            # Clear console (Windows). On macOS/Linux use 'clear'
            os.system('cls')
            hangman()

    # Intro
    print(ascii_art)

    # Choose a random Pokémon
    pokemon = random.choice(pokemon_list)

    # Create masked word (underscores for each letter)
    word_list = ["_" for _ in pokemon]

    # Track lives
    number_of_lifes = 0

    # Game loop
    while number_of_lifes < 7:
        # Win condition
        if "_" not in word_list:
            print(f"\n🎉 Congratulations! You caught {pokemon.upper()}! 🎉")
            print(pokemon_captured)
            return replay()

        # Show progress
        print("\n" + " ".join(word_list))
        user_guess = input("Guess a letter: ").lower()

        # Input validation
        if not user_guess.isalpha() or len(user_guess) != 1:
            print("*** Please enter a single alphabetical letter ***")
            continue

        # Correct guess
        if user_guess in pokemon:
            if user_guess in word_list:
                print(f"You already revealed '{user_guess}'. Try another!")
            else:
                for index, ch in enumerate(pokemon):
                    if ch == user_guess:
                        word_list[index] = user_guess
                print("✅ Correct guess!")
        else:
            # Wrong guess
            print("❌ Wrong guess! The wild Pokémon is resisting...")
            print(HANGMANPICS[number_of_lifes])
            number_of_lifes += 1

        # Remaining lives
        print(f"Poké Balls left: {7 - number_of_lifes}")

    # Lose condition
    print("\n💥 The wild Pokémon escaped! 💥")
    print(f"The Pokémon was: {pokemon.title()}")
    replay()

# Start the game
hangman()