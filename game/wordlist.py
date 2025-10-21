#I'll be getting words categories from respective files/
#and then will also get random words here.abs
# 
# ------------START OF WORD LISTING LOGIC--------------
#
#-----------------------------------------------------

from pathlib import Path
import random



def category_file(category:str):
    """
    Get the file path for a given category.
    
    Args:
        category: User's category input
        
    Assigns category_file according to the selected category
    """
    base_path = Path("words/categories")
    if category in ["animals","1"]:
        return base_path/"animals.txt"

    elif category in ["education","2"]:
        return base_path/"education.txt"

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
word=_get_random_word(category_file)




print(f"New Word selected from Category {category}, Length: {len(word)}")