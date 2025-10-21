
from ui.display import intro_header,letter_info,category_file
from game.ascii_art import show_hangman

intro_header()

category=input("Choose your category from the above:~ ").strip().lower()
category_file(category)
progress=["_"]*len(word)
print(' '.join(progress))

attempts=6

guessed_letters=[]

#function called from display.py to show remaining attempts and guessed letetrs.
letter_info(guessed_letters,attempts)