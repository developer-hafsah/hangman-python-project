#playable game():
#guesssing letters, updating progresss:

print("-"*20)

name= input("Enter your name: ")
age=int(input("Enter your age: "))

print(f"Player name:\t{name},\n\nPlayer Age:\t{age}")


guess_letter=input("Guess letters of a word:\t")
correct_words=[""]
guessed_words=[]
wrong_guesses=0

while wrong_guesses<=6:
    for i in range(len(correct_words)):
        if guess_letter in correct_words[i]:
            print("You guesssed correct letter!")
            while 
    else:
        wrong_guess+=1
        guess_letter=input("Guess letters of a word:\t")

    