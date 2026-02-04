import random
import time
# Pick a random alphabet from a-z
alphabet = random.choice('abcdefghijklmnopqrstuvwxyz')
def intro():
    print("May I ask you for your name?")
    # declaring name variable global so it can be accessed outside the function
    global name
    name = input() #asks for the name
    print(name + ", we are going to play a game. I am thinking of an alphabet between a and z")
    if(ord(alphabet)%2==0):
        x='even'
    else:
        x='odd'
    print("\nThis is an {} alphabet".format(x))
    time.sleep(.5)
    print("Go ahead. Guess!")
def pick():
    guessesTaken = 0
    if alphabet in 'aeiou':
        hint = 'vowel'
    else:
        hint = 'consonant'
    #if the number of guesses is less than 6
    while guessesTaken < 6:
        time.sleep(.25)
        #inserts the place to enter guess
        enter = input("Try and guess the alphabet: ")
        #check if a single alphabet was entered
        if len(enter) == 1 and enter.isalpha():
            guess = enter.lower()    
            guessesTaken = guessesTaken + 1 #adds one guess each time the player is wrong
            if guessesTaken < 6:
                if guess < alphabet:
                    print("The alphabet that you have entered comes before the correct alphabet")
                if guess > alphabet:
                    print("The alphabet that you have entered comes after the correct alphabet")
                if guess != alphabet:
                    time.sleep(.5)
                    print("Try Again!")
            #if the guess is right, then we are going to jump out of the while block
                if guess == alphabet:
                    break 
        else: #if a single alphabet wasn't entered
            print("Please enter a single alphabet from a-z")    
    if guess == alphabet:
        guessesTaken = str(guessesTaken)
        print("Congratulations " + name + "! You guessed the correct alphabet '" + alphabet + "' in " + guessesTaken + " attempts!")
    else:
        print("Sorry " + name + ". You've used all your attempts. The correct alphabet was '" + alphabet + "'. Better luck next time!")
intro()
pick()

        