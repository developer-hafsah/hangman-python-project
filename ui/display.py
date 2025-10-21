def intro_header():
    print("-"*50)

    print("\t\t\tWelcome to Hangman!")
    print("\t\t\t...Categories...\n\n\t\t\t1.Animals,\n\t\t\t2.Education,\n\t\t\t3.Fruits,\n\t\t\t4.Programming, \n\t\t\t5.Science")
    print("-"*50)
   

def letter_info(guessed_letters,attempts):
        
    print(f"\nRemaining Attempts: {attempts}")
    print(f"Guessed Letters:{guessed_letters}")

def footer():
    print("")