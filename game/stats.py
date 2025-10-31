
from pathlib import Path


def load_statistics():
    """
    Load statistics from stats.txt file.
    
    Returns:
        dict: Statistics dictionary with games_played, wins, losses, total_score
    """
    stats_file = Path("stats.txt")
    
    if not stats_file.exists():
     
        return {
            'games_played': 0,
            'wins': 0,
            'losses': 0,
            'total_score': 0
        }
    
    try:
        lines = stats_file.read_text().strip().split('\n')
        return {
            'games_played': int(lines[0]),
            'wins': int(lines[1]),
            'losses': int(lines[2]),
            'total_score': int(lines[3])
        }
    except (IndexError, ValueError):
        # Corrupted file - return defaults
        print(" Stats file corrupted, resetting statistics.")
        return {
            'games_played': 0,
            'wins': 0,
            'losses': 0,
            'total_score': 0
        }


def save_statistics(stats):
    """
    Save statistics to stats.txt file.
    
    Args:
        stats: Dictionary with statistics
    """
    stats_file = Path("stats.txt")
    content = f"{stats['games_played']}\n{stats['wins']}\n{stats['losses']}\n{stats['total_score']}"
    stats_file.write_text(content)
    print(f"---Statistics saved to {stats_file}")


def update_statistics(stats, won, score):
    """
    Update statistics after a game.
    
    """
    if won is None:
     
        print("--- Game quit - statistics not updated")
        return stats
    
    stats['games_played'] += 1
    
    if won:
        stats['wins'] += 1
        stats['total_score'] += score
    else:
        stats['losses'] += 1
    
    save_statistics(stats)
    return stats


def display_statistics(stats):
    """
    Display current statistics.
    

    """

    if stats['games_played'] == 0:
        win_rate = 0.0
        avg_score = 0.0
    else:
        win_rate = (stats['wins'] / stats['games_played']) * 100
        avg_score = stats['total_score'] / stats['games_played']
    
    print("\n" + "=" * 50)
    print("*****OVERALL STATISTICS******")
    print(f"Games Played: {stats['games_played']}")
    print(f"Wins: {stats['wins']} | Losses: {stats['losses']}")
    print(f"Win Rate: {win_rate:.2f}%")
    print(f"Average Score per Game: {avg_score:.2f}")
    print(f"Total Score: {stats['total_score']}")
    print("=" * 50)