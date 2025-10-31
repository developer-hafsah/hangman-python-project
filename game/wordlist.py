#I'll be getting words categories from respective files/
#and then will also get random words here.abs
# 
# ------------START OF WORD LISTING LOGIC--------------
#
#-----------------------------------------------------

from pathlib import Path
import random

base_path = Path("words/categories")

def category_file(category:str,base_path:Path):
    """
    Get the file path for a given category.
    
    Args:
        category: User's category input
        
    Assigns category_file according to the selected category
    """
    
    if category in ["animals","1"]:
        return base_path/"animals.txt"

    elif category in ["countries","2"]:
        return base_path/"countries.txt"

    elif category in ["fruits","3"]:

        return base_path/"fruits.txt"

    elif category in ["programming","4"]:
    
        return base_path/"programming.txt"

    elif category in ["science","5"]:
    
        return base_path/"science.txt"
    else:
        return Path("words/words.txt")






def _get_random_word(filePath:Path):
    """Function to guess a random word from file."""
    words=filePath.read_text().splitlines()
    return random.choice(words)





