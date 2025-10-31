from pathlib import Path
from datetime import datetime


def get_next_game_number():
    """Get next game number by checking existing folders."""
    log_path = Path("game_log")
    
    # Create folder if doesn't exist
    if not log_path.exists():
        log_path.mkdir(parents=True, exist_ok=True)
        return 1
    
    # Find existing game folders
    game_numbers = []
    for folder in log_path.iterdir():
        if folder.is_dir() and folder.name.startswith("game"):
            try:
                num = int(folder.name.replace("game", ""))
                game_numbers.append(num)
            except:
                pass
    
    # Return next number
    return max(game_numbers) + 1 if game_numbers else 1


def create_game_log(game_number, category, word, guessed_letters, wrong_guesses, 
                    won, score, remaining_attempts, stats):
    """Create log file for completed game."""
    
    # Create game folder (e.g., game_log/game1/)
    game_folder = Path(f"game_log/game{game_number}")
    game_folder.mkdir(parents=True, exist_ok=True)
    
    # Get timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Format guessed letters (they now come as "letter(C)" or "letter(W)")
    guess_lines = []
    wrong_list = []
    
    for i, guess_entry in enumerate(guessed_letters, 1):
        # Parse "letter(C)" or "letter(W)" format
        if '(C)' in guess_entry:
            guess = guess_entry.replace('(C)', '')
            result = "Correct"
        elif '(W)' in guess_entry:
            guess = guess_entry.replace('(W)', '')
            result = "Wrong"
            wrong_list.append(guess)
        else:
            # Fallback if format is different
            guess = guess_entry
            result = "Correct" if guess in word else "Wrong"
            if result == "Wrong":
                wrong_list.append(guess)
        
        guess_lines.append(f"{i}. {guess} → {result}")
    
    # Calculate win rate
    win_rate = (stats['wins'] / stats['games_played'] * 100) if stats['games_played'] > 0 else 0
    
    # Create log content
    log_content = f"""Game {game_number} Log
{'=' * 40}

Category: {category}
Word: {word}
Word Length: {len(word)}

Guesses (in order):
{chr(10).join(guess_lines) if guess_lines else 'No guesses made'}

Wrong Guesses List: {', '.join(wrong_list) if wrong_list else 'None'}
Wrong Guesses Count: {wrong_guesses}
Remaining Attempts at End: {remaining_attempts}

Result: {'Win' if won else 'Loss'}
Points Earned: {score}

{'=' * 40}
STATISTICS (after this game)
{'=' * 40}
Total Score: {stats['total_score']}
Games Played: {stats['games_played']}
Wins: {stats['wins']}
Losses: {stats['losses']}
Win Rate: {win_rate:.2f}%

Date & Time: {timestamp}
{'=' * 40}
"""
    
    # Write log file
    log_file = game_folder / "log.txt"
    log_file.write_text(log_content, encoding='utf-8')
    
    print(f"\n\n\n✓ Game log saved to: {log_file}")