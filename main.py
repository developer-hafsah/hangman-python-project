from pathlib import Path
import random

print("-"*50)

print("\t\t\tWelcome to Hangman!")
print("\t\t\t...Categories...\n\n\t\t\t1.Animals,\n\t\t\t2.Education,\n\t\t\t3.Fruits,\n\t\t\t4.Programming, \n\t\t\t5.Science")
print("-"*50)
category=input("Choose your category from the above:~ ").strip().lower()
#file path using pathlib
base_path = Path("words/categories")

#assigning respective files according to selected category
if category in ["animals","1"]:
    category_file=base_path/"animals.txt"

elif category in ["education","2"]:
    category_file=base_path/"education.txt"

elif category in ["fruits","3"]:

    category_file=base_path/"fruits.txt"

elif category in ["programming","4"]:
   
    category_file=base_path/"programming.txt"

elif category in ["science","5"]:
  
    category_file=base_path/"science.txt"
else:
    category_file=Path("words/words.txt")

#defining function to get random word:
def _get_random_word(filePath:Path):
    """Function to guess a random word from file."""
    words=filePath.read_text().splitlines()
    return random.choice(words)
word=_get_random_word(category_file)

# this is selected word from category:
print(f"New Word selected from Category {category}, Length: {len(word)}")
#progress of underscores
progress=["_"]*len(word)
print(progress)
#default attempts
attempts=len(word)+2
#guessed letter's list at start.
guessed_letters=[]
#remaining attempt at start.
print(f"\nRemaining Attempts: {attempts}")
#print(f"Guessed Letters:{guessed_letters}")





choice= input("Enter a letter (or type 'guess' to guess full word, 'quit' to exit):~ ").strip().lower()



while attempts > 0 and "_" in progress:
    if choice in ["q" , "quit"]:
        print("Leaving Game...Goodbye...")
    # all your guessing logic here


    elif choice=="guess":
        guess=input("Enter full word guess here: ").strip().lower()
        if guess==word:
            print(f"You guessed right.\nYour Guess: {guess}\nWord:\t{word}")
        else:
            attempts-=1
            print(f"Wrong Full Word Attempt! Attempts left{attempts}")




    elif choice in word:
        print(f"Correct! Progress: {choice}")
        print(f"{choice}")
        break



    else:
        attempts-=1
        print(f"Wrong! Remaining Attempts{attempts}")


    
    
       
