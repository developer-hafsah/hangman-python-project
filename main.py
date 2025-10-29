
from ui.display import intro_header,letter_info
from game.wordlist import category_file,_get_random_word,base_path
from game.scoring import calculate_score, display_score
from game.engine import play_game
from game.stats import save_statistics,load_statistics,update_statistics,display_statistics
stats=load_statistics()
intro_header()

category=input("Choose your category from the above:~ ").strip().lower()

selected_file=category_file(category,base_path)
word=_get_random_word(selected_file)
progress=["_"]*len(word)
print(' '.join(progress))

print(f"New Word selected from Category {category}, Length: {len(word)}")


guessed_letters=[]
attempts=6



letter_info(guessed_letters,attempts)

won, remaining_attempts, wrong_guesses = play_game(word, attempts, progress, guessed_letters)


if won is not None:  
    score = calculate_score(len(word), wrong_guesses, won)
    display_score(score, len(word), wrong_guesses)
    stats = update_statistics(stats,won,score)
    display_statistics(stats)
else:
    print("\nGame Ended without completion. No stats recorded")

