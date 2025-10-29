
def show_hangman(wrong_count):
    """
    Display hangman based on number of WRONG guesses. (0-6)
    """
    stages = [
     
        """
           --------
           |       |
           |      🙂
           |       
           |       
           |      
           -
        """,
   
        """
           --------
           |       |
           |      🙂
           |       |
           |       
           |      
           -
        """,
   
        """
           --------
           |       |
           |      😐
           |      \\|
           |       
           |      
           -
        """,
    
        """
           --------
           |       |
           |      😟
           |     \\|/
           |       
           |      
           -
        """,
      
        """
           --------
           |       |
           |      😟
           |     \\|/
           |       |
           |      
           -
        """,
     
        """
           --------
           |       |
           |      😢
           |     \\|/
           |       |
           |      /
           -
        """,
      
        """
           --------
           |       |
           |      😵
           |     \\|/
           |       |
           |      / \\
           -
        """
    ]
    

    if wrong_count < 0:
        wrong_count = 0
    elif wrong_count > 6:
        wrong_count = 6
    
    print(stages[wrong_count])