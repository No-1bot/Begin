import random


def get_random_word():
    """
    Selects a random word from a predefined list.
    You can expand this list with more words!
    """
    words = ["python", "hangman", "bigger", "luxurious", "monkey", "humorous", "consistent", "matchstick", "mountain"
             "challenge", "keyboard", "ytterbium", "quixotic", "chocolate",
             "syzygy", "sphynx", "internet", "ophthalmologist", "application", "Aeronautical", "Naruto"]

    return random.choice(words).upper()


def display_hangman(attempts_left):
    """
    Displays the hangman figure based on the number of attempts left.
    """
    stages = [

        """
         -----
         |   |
         O   |
        /|\\  |
        / \\  |
             |
        -------
      """,

        """
         -----
         |   |
         O   |
        /|\\  |
        /    |
             |
        -------
      """,

        """
         -----
         |   |
         O   |
        /|\\  |
             |
             |
        -------
      """,

        """
         -----
         |   |
         O   |
        /|   |
             |
             |
        -------
      """,

        """
         -----
         |   |
         O   |
         |   |
             |
             |
        -------
      """,

        """
         -----
         |   |
         O   |
             |
             |
             |
        -------
      """,

        """
         -----
         |   |
             |
             |
             |
             |
        -------
      """
    ]

    return stages[6 - attempts_left]


def play_hangman():
    """
    Plays the Hangman game.
    """
    word = get_random_word()
    word_letters = set(word)
    guessed_letters = set()
    incorrect_guesses = 0
    max_attempts = 6

    print("Let's play Hangman!")

    while incorrect_guesses < max_attempts:

        display_word = [
            letter if letter in guessed_letters else '_' for letter in word]

        print(display_hangman(max_attempts - incorrect_guesses))
        print("Word: " + " ".join(display_word))
        print(f"Guessed letters: {' '.join(sorted(list(guessed_letters)))}")
        print(f"Attempts left: {max_attempts - incorrect_guesses}")

        guess = input("Guess a letter: ").upper()

        if not guess.isalpha() or len(guess) != 1:
            print("Invalid input. Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You've already guessed that letter. Try again.")
        elif guess in word_letters:
            print(f"Good guess! '{guess}' is in the word.")
            guessed_letters.add(guess)
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            guessed_letters.add(guess)
            incorrect_guesses += 1

        if all(letter in guessed_letters for letter in word_letters):
            print(display_hangman(max_attempts - incorrect_guesses))
            print("Word: " + word)
            print("Congratulations! You guessed the word!")
            break

    if incorrect_guesses == max_attempts:
        print(display_hangman(0))
        print("Game Over! You ran out of attempts.")
        print(f"The word was: {word}")


play_hangman()
