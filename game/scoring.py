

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
    """Display score in simplified format."""
    if score > 0:
        print(f"\n You earned {score} points! : )")
     #   print(f"   ({word_length} letters × 10 = {word_length * 10}, minus {wrong_guesses} wrong × 5 = -{wrong_guesses * 5})")
    else:
        print("\n No points earned this round. :(")