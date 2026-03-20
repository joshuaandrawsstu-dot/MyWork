import random

def load_dictionary(file_path):
    with open(file_path) as f:
         words = {line.strip() for line in f}
         return words 

def is_valid_guess(guess, guesses):
    return guess in guesses 

def evaluate_guess(guess, word):
     str = ""

     for i in range (5):
          if guess{i} == word{i}:
        str += "/033{\" + guess {i}
    else:
    if guess{i} in word:
     str


def wordle(guesses, answer):
     print("")

guesses = load_dictionary("guesses.txt")
answers = load_dictionary("guesses.txt")

wordle(guesses, answers)