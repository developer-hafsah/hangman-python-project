# game/engine.py
from game.ascii_art import show_hangman


def play_game(word, attempts, progress, guessed_letters):
    """
    Run the main game loop.
    Args: 
        word: random word selected from categories/words.txt
        attempts: Number of attempts, remaining attempts
        progress: List of correctly guessed letters
        guessed_letters: List of guessed letters (wrong+right)
    
    Returns:
        tuple: (won: bool, remaining_attempts: int, wrong_guesses: int)
    """
    wrong_guesses = 0
    
    while attempts > 0 and "_" in progress:
        
        choice = input("Enter a your guess(letter/letters/word) or type 'quit' to exit):~ ").strip().lower()
        
        # ========== QUIT ==========
        if choice in ["quit", "exit", "q"]:
            print("\nLeaving the game! Take CARE BUD. BYE....")
            return None, attempts, wrong_guesses
        
        # ========== VALIDATION: Empty Input ==========
        if not choice:
            print("Please Enter Something!")
            continue
        
        # ========== VALIDATION: Only Letters ==========
        if not choice.isalpha():
            print("Please enter only Letters!")
            continue
        
        # ========== CASE 1: SINGLE CHARACTER ==========
        if len(choice) == 1:
            
            if choice in guessed_letters:
                print(" Letter Already Guessed!")
                continue
            
            guessed_letters.append(choice)
            print(f"Guessed Letters: {guessed_letters}")
            
            if choice in word:
                for i, letter in enumerate(word):
                    if letter == choice:
                        progress[i] = choice
                print(f"✓ Letter Guessed Correctly! Progress -> {choice}")
            else:
                attempts -= 1
                wrong_guesses += 1
                print(f"✗ Wrong Guess! Remaining Attempts: {attempts}")
                show_hangman(wrong_guesses)
            
            print(f"Word: {' '.join(progress)}")
        
        # ========== CASE 2: MULTIPLE CHARACTERS ==========
        else:
            # Check 1: Is it the EXACT word?
            if choice == word:
                progress = list(word)
                print(f"✓✓✓ PERFECT! You guessed the complete word: '{word.upper()}'")
                break  # Exit loop - player won!
            
            # Check 2: Same length as word? Then it's a full word guess (wrong)
            if len(choice) == len(word):
                attempts -= 1
                wrong_guesses += 1
                print(f"✗ Wrong word guess! '{choice}' is not the word.")
                print(f"Remaining Attempts: {attempts}")
                show_hangman(wrong_guesses)
                print(f"Word: {' '.join(progress)}")
                continue
            
            # Check 3: Look for CONSECUTIVE substring match
            found_consecutive = False
            
            # Try each position in the word
            for i in range(len(word) - len(choice) + 1):
                # Check if choice matches consecutively at position i
                if word[i:i+len(choice)] == choice:
                    found_consecutive = True
                    
                    # Reveal ALL occurrences of each letter in the guess
                    for letter in set(choice):  # Use set to get unique letters
                        for j, word_letter in enumerate(word):
                            if word_letter == letter:
                                progress[j] = letter
                        
                        if letter not in guessed_letters:
                            guessed_letters.append(letter)
                    
                    print(f"✓ Correct! '{choice}' matched.")
                    print(f"   All occurrences of these letters revealed!")
                    break
            
            if not found_consecutive:
                # Not found consecutively - wrong guess
                attempts -= 1
                wrong_guesses += 1
                print(f"✗ Wrong! '{choice}' not found in the word")
                print(f"Remaining Attempts: {attempts}")
                show_hangman(wrong_guesses)
            
            print(f"Word: {' '.join(progress)}")
            print(f"Guessed Letters: {guessed_letters}")
    
    # ========== GAME OVER - Check Result ==========
    if "_" not in progress:
        print("\n" + "=" * 50)
        print(" Congratulations You WON! ")
        print("=" * 50)
        return True, attempts, wrong_guesses
    elif attempts == 0:
        print("\n" + "=" * 50)
        print(f"You lose! You are out of attempts")
        print(f"--> The Word was: {word.upper()}")
        print("=" * 50)
        return False, 0, wrong_guesses