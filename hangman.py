#Hangman Game - Complete Version
# Name: p.abhilesh sai
# Time spent: 2 hrs

import random 
import string

# ---------------- Helper Code ----------------
WORDLIST_FILENAME = "words.txt"

def load_words():
    """
    Returns a list of valid words from words.txt
    """
    print("Loading word list from file...")
    with open(WORDLIST_FILENAME, 'r') as inFile:
        wordlist = inFile.read().split()
    print(f"{len(wordlist)} words loaded.")
    return wordlist

def choose_word(wordlist):
    """
    Returns a word at random from the wordlist
    """
    return random.choice(wordlist)

# ---------------- Helper Functions ----------------

def is_word_guessed(secret_word, letters_guessed):
    """
    Returns True if all letters of secret_word are in letters_guessed
    """
    for letter in secret_word:
        if letter not in letters_guessed:
            return False
    return True

def get_guessed_word(secret_word, letters_guessed):
    """
    Returns the current guessed word with underscores for missing letters
    """
    guessed = ''
    for letter in secret_word:
        if letter in letters_guessed:
            guessed += letter
        else:
            guessed += '_ '
    return guessed

def get_available_letters(letters_guessed):
    """
    Returns a string of letters that have not been guessed
    """
    all_letters = string.ascii_lowercase
    available = ''
    for letter in all_letters:
        if letter not in letters_guessed:
            available += letter
    return available

# ---------------- Main Game ----------------

def hangman(secret_word):
    """
    Starts up an interactive game of Hangman
    """
    guesses_remaining = 6
    warnings_remaining = 3
    letters_guessed = []

    print("Welcome to the game Hangman!")
    print(f"I am thinking of a word that is {len(secret_word)} letters long.")
    print(f"You have {warnings_remaining} warnings left.")

    vowels = 'aeiou'

    while guesses_remaining > 0 and not is_word_guessed(secret_word, letters_guessed):
        print("------------")
        print(f"You have {guesses_remaining} guesses left.")
        print("Available letters:", get_available_letters(letters_guessed))
        guess = input("Please guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            # Invalid input
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print(f"Oops! That is not a valid letter. You have {warnings_remaining} warnings left.")
            else:
                guesses_remaining -= 1
                print(f"Oops! That is not a valid letter. You have no warnings left so you lose one guess.")
            continue

        if guess in letters_guessed:
            # Already guessed
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print(f"Oops! You've already guessed that letter. You now have {warnings_remaining} warnings left.")
            else:
                guesses_remaining -= 1
                print(f"Oops! You've already guessed that letter. You have no warnings left so you lose one guess.")
            continue

        # Add guess to letters_guessed
        letters_guessed.append(guess)

        if guess in secret_word:
            # Correct guess
            print("Good guess:", get_guessed_word(secret_word, letters_guessed))
        else:
            # Incorrect guess
            print("Oops! That letter is not in my word:", get_guessed_word(secret_word, letters_guessed))
            if guess in vowels:
                guesses_remaining -= 2
            else:
                guesses_remaining -= 1

    print("------------")
    if is_word_guessed(secret_word, letters_guessed):
        unique_letters = len(set(secret_word))
        total_score = guesses_remaining * unique_letters
        print("Congratulations, you won!")
        print(f"Your total score for this game is: {total_score}")
    else:
        print(f"Sorry, you ran out of guesses. The word was {secret_word}.")

# ---------------- Hangman With Hints ----------------

def match_with_gaps(my_word, other_word):
    """
    Returns True if all non-underscore letters of my_word match other_word
    """
    my_word_clean = my_word.replace(" ", "")
    if len(my_word_clean) != len(other_word):
        return False

    for mw, ow in zip(my_word_clean, other_word):
        if mw != '_' and mw != ow:
            return False
        if mw == '_' and ow in my_word_clean:
            return False
    return True

def show_possible_matches(my_word, wordlist):
    """
    Prints all words from wordlist that match my_word pattern
    """
    matches = [word for word in wordlist if match_with_gaps(my_word, word)]
    if matches:
        print("Possible word matches are:")
        print(' '.join(matches))
    else:
        print("No matches found")

def hangman_with_hints(secret_word, wordlist):
    """
    Starts Hangman game but allows '*' to show possible word matches
    """
    guesses_remaining = 6
    warnings_remaining = 3
    letters_guessed = []

    print("Welcome to the game Hangman!")
    print(f"I am thinking of a word that is {len(secret_word)} letters long.")
    print(f"You have {warnings_remaining} warnings left.")

    vowels = 'aeiou'

    while guesses_remaining > 0 and not is_word_guessed(secret_word, letters_guessed):
        print("------------")
        print(f"You have {guesses_remaining} guesses left.")
        print("Available letters:", get_available_letters(letters_guessed))
        guess = input("Please guess a letter: ").lower()

        if guess == '*':
            show_possible_matches(get_guessed_word(secret_word, letters_guessed), wordlist)
            continue

        if not guess.isalpha() or len(guess) != 1:
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print(f"Oops! That is not a valid letter. You have {warnings_remaining} warnings left.")
            else:
                guesses_remaining -= 1
                print(f"Oops! That is not a valid letter. You have no warnings left so you lose one guess.")
            continue

        if guess in letters_guessed:
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print(f"Oops! You've already guessed that letter. You now have {warnings_remaining} warnings left.")
            else:
                guesses_remaining -= 1
                print(f"Oops! You've already guessed that letter. You have no warnings left so you lose one guess.")
            continue

        letters_guessed.append(guess)

        if guess in secret_word:
            print("Good guess:", get_guessed_word(secret_word, letters_guessed))
        else:
            print("Oops! That letter is not in my word:", get_guessed_word(secret_word, letters_guessed))
            if guess in vowels:
                guesses_remaining -= 2
            else:
                guesses_remaining -= 1

    print("------------")
    if is_word_guessed(secret_word, letters_guessed):
        unique_letters = len(set(secret_word))
        total_score = guesses_remaining * unique_letters
        print("Congratulations, you won!")
        print(f"Your total score for this game is: {total_score}")
    else:
        print(f"Sorry, you ran out of guesses. The word was {secret_word}.")


# ---------------- Main Execution ----------------
if __name__ == "__main__":
    wordlist = load_words()
    # To play regular hangman:
    # secret_word = choose_word(wordlist)
    # hangman(secret_word)

    # To play hangman with hints:
    secret_word = choose_word(wordlist)
    hangman_with_hints(secret_word, wordlist)