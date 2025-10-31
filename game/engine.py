
from game.ascii_art import show_hangman


def play_game(word, attempts, progress, guessed_letters):
    """
    Run the main game loop.
    Args: 
        word: random word selected from categories/words.txt
        attempts: Number of attempts, remaining attempts
        progress: List of correctly guessed letters
        guessed_letters: List of ALL guesses with results (format: "letter(C/W)")
    
    Returns:
        tuple: (won: bool, remaining_attempts: int, wrong_guesses: int)
    """
    wrong_guesses = 0
    already_guessed = []  #tracking guessed letters
    
    while attempts > 0 and "_" in progress:
        
        choice = input("\nEnter your guess (letter/letters/word) or 'quit' to exit: ").strip().lower()
        
        #quit
        if choice in ["quit", "exit"]:
            print("\nLeaving the game! Take CARE BUD. BYE....")
            return None, attempts, wrong_guesses
        
        #validation for empty input
        if not choice:
            print(" Please Enter Something!")
            continue
        
        # validation for onlyletters, no other input than letters
        if not choice.isalpha():
            print("Please enter only Letters!")
            continue
        
        #check if letter is already guessed or not
        if choice in already_guessed:
            print("Already Guessed! Try something else.")
            continue
        
        already_guessed.append(choice)
        
        # ========== CASE 1: SINGLE LETTER ==========
        if len(choice) == 1:
            if choice in word:
                # Reveal all occurrences of the letter
                for i, letter in enumerate(word):
                    if letter == choice:
                        progress[i] = choice
                guessed_letters.append(f"{choice}(C)")
                print(f"\nCorrect! Progress: {' '.join(progress)}")
            else:
                attempts -= 1
                wrong_guesses += 1
                guessed_letters.append(f"{choice}(W)")
                print(f"\nWrong! Progress: {' '.join(progress)}")
                print(f"Remaining Attempts: {attempts}")
                show_hangman(wrong_guesses)
            
            print(f"Guessed: {', '.join(guessed_letters)}")
        
        # ========== CASE 2: MULTIPLE CHARACTERS ==========
        else:
            # Check if it's the EXACT full word
            if choice == word:
                progress = list(word)
                guessed_letters.append(f"{choice}(C)")
                print(f"\n----------PERFECT! You guessed the complete word: '{word.upper()}'")
                break
            
            # Check for CONSECUTIVE substring match
            found_consecutive = False
            
            for i in range(len(word) - len(choice) + 1):
                if word[i:i+len(choice)] == choice:
                    found_consecutive = True
                    
                    # Reveal the consecutive substring
                    for j in range(i, i + len(choice)):
                        progress[j] = word[j]
                    
                    guessed_letters.append(f"{choice}(C)")
                    print(f" Correct! '{choice}' found in sequence.")
                    print(f"Progress: {' '.join(progress)}")
                    break
            
            if not found_consecutive:
                # Wrong guess - not found consecutively
                attempts -= 1
                wrong_guesses += 1
                guessed_letters.append(f"{choice}(W)")
                print(f"✗ Wrong! '{choice}' not found as consecutive letters.")
                print(f"Progress: {' '.join(progress)}")
                print(f"Remaining Attempts: {attempts}")
                show_hangman(wrong_guesses)
            
            print(f"Guessed: {', '.join(guessed_letters)}")
    
    # Game Over, Check Result
    if "_" not in progress:
        print("\n" + "=" * 50)
        print("****Congratulations You WON! ****")
        print("=" * 50)
        return True, attempts, wrong_guesses
    elif attempts == 0:
        print("\n" + "=" * 50)
        print(f"You lose! You are out of attempts")
        print(f"The Word was: {word.upper()}")
        print("=" * 50)
        return False, 0, wrong_guesses