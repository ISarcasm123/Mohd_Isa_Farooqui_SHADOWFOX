import random

List_of_words = [
    # Easy
    "apple",
    "tiger",
    "chair",
    "bread",
    "river",
    "phone",
    "plant",
    "music",
    "cloud",
    "train",

    # Medium
    "python",
    "laptop",
    "journey",
    "diamond",
    "library",
    "mystery",
    "picture",
    "holiday",
    "blanket",
    "monster",
]

hangman_stages = [
"""
  ______
  |
  |
  |
 _|_
 """
 ,
 """
   ______
  |    |
  |    O
  |
 _|_
 """
 ,
 """
   ______
  |    |
  |    O
  |    |
 _|_
"""
,
"""
   ______
  |    |
  |    O
  |    | \ \
 _|_  
"""
,
"""
   ______
  |    |
  |    O
  |  / | \
 _|_
 """
 ,
"""
     ______
  |    |
  |    O
  |  / | \\
 _|_  / 
"""
 ,
"""
     ______
  |    |
  |    O
  |  / | \\
 _|_  / \\
"""
 ]
random_word_index = random.randint(0,29)
random_word = List_of_words[random_word_index]

word_letters_count = int(len(random_word))

incorrect_guess_count = 0

display_word = ["_"] * word_letters_count

guessed_letters = set()

print("\n\nHello player, Welcome to HANGMAN" \
"\nThe word has been generated and left untouched for you to guess letter by letter")


while ("".join(display_word) != random_word):

    print(hangman_stages[incorrect_guess_count], "\n")
    print(" ".join(display_word))

    guess = input("\nEnter a letter : ").lower()
    if len(guess) !=1 or not guess.isalpha():
        print("Incorrect input! \nThe guess must be single character \nDo not use any integer character ")
        continue

    if guess in guessed_letters:
        print("You have already tried this letter!\n")
        continue
    else:
        guessed_letters.add(guess)

    if guess in random_word:
        for i in range(word_letters_count):
            if random_word[i] == guess:
                display_word[i] = guess
    else:
        incorrect_guess_count += 1

    if incorrect_guess_count == 6:
        print(hangman_stages[incorrect_guess_count])
        break

if "".join(display_word) == random_word:
    print("\nYay! You won. Guessed the word correctly")
    print(display_word)
else:
    print("\nEeh! The man hung himself.") 
    