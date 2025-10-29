
from game.ascii_art import show_hangman




def play_game(word,attempts,progress,guessed_letters):
    """
    Run the main game loop.
    Args: 
    word: random word selected from categories/words.txt
    attempt:Number of attempts,remaining attempts
    progress: List of correctly guessed letters
    guessed_letters:List of guessed letters(wrong+right)
    
    """
    wrong_guesses=0
  #  max_attempts=6
    while attempts >0 and "_" in progress:


        choice= input("Enter a letter (or type 'guess' to guess full word, 'quit' to exit):~ ").strip().lower()
        if len(choice)==1:
            
                if choice in guessed_letters:
                    print("Letter already Guessed!")
                    continue
                guessed_letters.append(choice)
                print(guessed_letters)

                if choice in word:
                    for i,letter in enumerate(word):
                        if letter==choice:
                            progress[i]=choice
                            print(f"Letter Guessed Correctly! \nProgress: {choice}")
                            print(guessed_letters)
                    
                
            
                else:
                    attempts-=1
                    wrong_guesses+=1
                    print(f"Wrong Guess! Remaining Attempts: {attempts}")
                    show_hangman(6-wrong_guesses)

                    
                print(' '.join(progress))

            
                    

        elif len(choice)!=1:
            if choice in ["guess"]:
                guess=input("Enter your complete word guess: ")
                if guess == word:
                    progress=list(word)
                    print("Word Guessed Right!")
                    break
                else:
                    print("Word Guessed Wrong! Try Again")
                    attempts-=1
                    wrong_guesses+=1
                    print(f"Remaining Attempts:{attempts}")
                   # show_hangman(attempts)
                     
                    show_hangman(6-attempts)
                    continue

            elif choice in ["quit","q"]:
                print("Leaving the game! Take CARE BUD. BYE....")
                return None,attempts,wrong_guesses
                
            else:
                print("\n\n\t\tEnter a Valid Choice: ")

    if "_" not in progress:
        print("Congratulations You wON!")
        return True,attempts, wrong_guesses
    elif attempts==0:
        print(f"You lose! You are out of attempts\n\n-->The Word was: {word}")
        return False, 0, wrong_guesses
        
        

