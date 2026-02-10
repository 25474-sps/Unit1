# importing the random library to save me from doing a 0-100 array
import random

# setting all the variables up
games_played = 0
total_guesses_all_games = 0
play_again = True  # let us join the while loop

#Load saved data from file at the start
try: # Try to open the file and read what we saved 
    file = open("game_stats.txt", "r")
    games_played = int(file.readline())  # Read first line (how games we had played)
    total_guesses_all_games = int(file.readline())  # Read second line (total guesses)
    file.close()
    print(f"Welcome back! You've played {games_played} games before this one, so well start off from there.")
except:
    # If file doesn't exist, start fresh
    print("This is your first time so we will start some new game stats") #
number_stats = {}  # This will store {number: [total_guesses, times_seen]}
#Load number stats from file
try:
    file = open("number_stats.txt", "r") #open out file
    for line in file: #this is the formattinggg
        parts = line.split(",")  # seperated by comma
        number = int(parts[0])  # the first part is the number
        total = int(parts[1])  # Second is total guesses
        times = int(parts[2])  # Third is times its been seen
        number_stats[number] = [total, times] #this is going to be what the format for each one is
    file.close() #close the file
except:
    pass #dont freak out
while play_again == True:  # if we want to play/keep playing
    random_number = random.randint(0, 100) #0-100
    correct_guess = False  #we havnt gotten it right yet
    games_played += 1  #add one to the games played because we are now playing a new game
    guess_range = [0, 100] #to start with, we can guess anywhere between 0-100
    user_guesses_this_game = 0  #because we are starting we havnt teied any guesses yet
    
    print(f"Game #: {games_played}") #tell them how many games we have played so that they can keep track as well
    print(f"Guess between {guess_range[0]} and {guess_range[1]}") #tell them to guess between the upper and lower bounderis (this will change throughout the game)
    
    # checking if its correct etc
    while correct_guess == False: #becasue we havnt gotten it correct yet, were going to go through the checks and updates
        user_guess = int(input("Your guess: "))  # Get the guess from user
        user_guesses_this_game += 1 #add one each time we go through the loop becasue we have now said our new guess 
        
        if user_guess == random_number: #if its correct
            print("Correct Guess!") #tell them
            correct_guess = True #exit the loop
        elif user_guess < random_number: #if the guess is less then the random number
            print(f"number is greater than {user_guess}") #tell them the number is greater then the guess
            guess_range[0] = user_guess + 1 #update the guess range
            print(f"It is within the range of {guess_range}") #tell them the new range
        elif user_guess > random_number: #if the guess is greater then the random number
            print(f"number is less than {user_guess}") #tell them
            guess_range[1] = user_guess - 1 #update the new range 
            print(f"It is within the range of {guess_range}") #tell them what the new range is 
    
    # calculate all of the stats
    total_guesses_all_games += user_guesses_this_game #calc the total guesses all game
    average_guesses = total_guesses_all_games / games_played #now calc the averages guesses
    
    # Save stats for this specific number
    if random_number in number_stats: #
        # If we've seen this number before, add to existing stats
        number_stats[random_number][0] += user_guesses_this_game  #Add guesses
        number_stats[random_number][1] += 1  #Add 1 to times seen
    else:
        number_stats[random_number] = [user_guesses_this_game, 1] # First time seeing this number

    
    #GCalculate and show average for this number
    number_average = number_stats[random_number][0] / number_stats[random_number][1] #calc the average
    print(f"The number was {random_number}. Your average for this number is {number_average:.2f}") #tell the user
    
    print(f"Well done! That was your {games_played} game. Your current average is {average_guesses:.2f}. All of this data has now been recorded so please feel free to continue playing.")
    
    response = input("\nPlay again? (yes/no): ").lower() #ask if they want to play again
    if response not in ['yes', 'y']: #if they dont say yes
        #Save overall stats to file 
        file = open("game_stats.txt", "w") #open the file
        file.write(str(games_played) + "\n")  #Save the new games played
        file.write(str(total_guesses_all_games) + "\n")  # Save the total guesses in the doc
        file.close() #close the file
        
        #Save number stats to file
        file = open("number_stats.txt", "w")
        for number in number_stats:
            total = number_stats[number][0]
            times = number_stats[number][1]
            file.write(f"{number},{total},{times}\n")  #Save it as: number, total, times
        file.close()
        
        print("All stats saved are saved! We will pick upi from here next game.")
        play_again = False