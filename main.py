
from ui.display import intro_header, letter_info
from game.wordlist import category_file, _get_random_word, base_path
from game.engine import play_game
from game.scoring import calculate_score, display_score
from game.stats import load_statistics, update_statistics, display_statistics
from game_log.gamelog import get_next_game_number, create_game_log


def main():
    """Main game loop - allows multiple games in one session."""
    
    # Load statistics once at start
    stats = load_statistics()
    
    # Play again loop
    while True:
        intro_header()
        
        category = input("Choose your category from the above: ").strip().lower()
        
        selected_file = category_file(category, base_path)
        word = _get_random_word(selected_file)
        progress = ["_"] * len(word)
        print(' '.join(progress))
        
        print(f"New Word selected from Category {category}, Length: {len(word)}")
        
        guessed_letters = []
        attempts = 6
        
        letter_info(guessed_letters, attempts)
        
        # Play game
        won, remaining_attempts, wrong_guesses = play_game(word, attempts, progress, guessed_letters)
        
        # Process results (only if didn't quit)
        if won is not None:
            score = calculate_score(len(word), wrong_guesses, won)
            display_score(score, len(word), wrong_guesses)
            
            # Update stats
            stats = update_statistics(stats, won, score)
            display_statistics(stats)
            
            # Create game log
            game_num = get_next_game_number()
            create_game_log(game_num, category, word, guessed_letters, wrong_guesses,
                          won, score, remaining_attempts, stats)
        
        # Ask to play again
        play_again = input("\n Play again? (y/n): ").strip().lower()
        if play_again not in ['y', 'yes']:
            print("\n" + "=" * 50)
            print("Thanks for playing Hangman! Goodbye! ")
            print("=" * 50)
            break
        
        print("\n" + "=" * 50 + "\n")  


if __name__ == "__main__":
    main()