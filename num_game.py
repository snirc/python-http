import random

def play():
    success = False
    score = 100
    comouter_number = random.randint(1, 100)
    print("**** SICRET NUMBER ***")
    while success == False:

        try:
            player_number = int(input("what is my number: "))
            if player_number > comouter_number:
                print("Your number is beeger")
            elif player_number < comouter_number:
                print("Your number is smaler")
            else:
                success = True
        except Exception as e:
            print(f"Error: {e}")
        score -= 1

    print(f"“You did it!!! Your Score:  {score} !!!")


start_game = True
while start_game:
    play()
    again = input("again: ")
    if again != "y":
        start_game = False

   
