# game/scoring.py

def calculate_score(word_length, wrong_guesses, won):
    """
    Calculate score: (word_length × 10) - (wrong_guesses × 5)
    Returns 0 if lost.
    """
    if not won:
        return 0
    
    base_score = word_length * 10
    penalty = wrong_guesses * 5
    score = base_score - penalty
    
    return max(0, score) 

def display_score(score, word_length, wrong_guesses):
    """Display score with breakdown."""
    print("\n" + "=" * 50)
    print(" - - - - - - SCORE BREAKDOWN - - - - - - ")
    print(f"Word Length: {word_length} letters × 10 = {word_length * 10} points")
    print(f"Wrong Guesses: {wrong_guesses} × 5 = {wrong_guesses * 5} penalty")
    print(f"Final Score: {score} points")
    print("=" * 50)