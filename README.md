# Hangman Game

A terminal-based Hangman game with categories, scoring, and persistent statistics.

## How to Run

```bash
python main.py
```

Make sure you're in the `Assignment1_Hangmangame/` directory before running.

## Project Structure

```
Assignment1_Hangmangame/
├── main.py              # Entry point
├── game/                # Core game logic
│   ├── engine.py        # Game loop
│   ├── wordlist.py      # Word loading
│   ├── ascii_art.py     # Hangman drawings
│   ├── scoring.py       # Score calculation
│   └── stats.py         # Statistics tracking
├── ui/
│   └── display.py       # Display functions
├── words/
│   ├── words.txt        # Default wordlist (1000+ words)
│   └── categories/      # Category-specific word files
│       ├── animals.txt
│       ├── countries.txt
│       ├── fruits.txt
│       ├── programming.txt
│       └── science.txt
├── game_log/            # Auto-generated game logs
│   ├── game1/
│   │   └── log.txt
│   └── game2/
│       └── log.txt
├── stats.txt            # Persistent statistics file
└── README.md
```

## Categories

The game includes 5 categories:
1. **Animals** - Animal names
2. **Countries** - Country Names
3. **Fruits** - Fruit names
4. **Programming** - Programming concepts
5. **Science** - Scientific terms

If no valid category is selected, the game uses all words from `words/words.txt`.

## Wordlist Format

- Each word file contains one word per line
- Words are lowercase
- Total word count: 1000+ words across all files

## Scoring Method

**Formula:** `(Word Length × 10) - (Wrong Guesses × 5)`

**Example:**
- Word: "python" (6 letters)
- Wrong guesses: 2
- Score: (6 × 10) - (2 × 5) = 60 - 10 = **50 points**

If you lose, you get **0 points** for that round.

## Game Rules

- **Maximum wrong guesses:** 6
- You can guess:
  - Single letters
  - Full words
- Wrong full-word guess counts as 1 wrong attempt
- Repeated guesses are not penalized (just notified)
- Case insensitive (A = a)

## Logging System

Each game automatically creates a log folder:
- Format: `game_log/game1/`, `game_log/game2/`, etc.
- Each folder contains `log.txt` with:
  - Selected category and word
  - All guesses (in order)
  - Wrong guess count
  - Final result (Win/Loss)
  - Score earned
  - Updated statistics
  - Timestamp

Logs are created automatically - no manual setup needed!

## Statistics Tracked

The game tracks across all sessions:
- **Games Played**
- **Wins / Losses**
- **Total Score**
- **Win Rate (%)** 
- **Average Score per Game**

Statistics are saved in `stats.txt` and persist between sessions.

## Features

✅ Modular code structure  
✅ Input validation  
✅ ASCII art hangman (0-6 states)  
✅ Persistent statistics  
✅ Automatic game logging  
✅ Multiple game sessions  
✅ Category selection  



## Requirements

- Python 3.6+
- No external libraries required (uses only standard library)

---

**Author:** Hafsah Siddiqah 
**Course:** Advanced Python Programming 
**Date:** 31 October 2025