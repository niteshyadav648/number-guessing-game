import random
print("welcome to Number Guessing challenge\n")
n=int(input("from 1 to where you want to guess:"))
#choosing a random number between 1 to 100
number = random.randint(1,n)
print(f"\nI have choose a number between 1 to {n}\n")

while 1:
    chances=5
    score=100
    print("\nI have selected a number between 1 and 100")
    print("You have 7 chances to guess it!")

    while chances > 0:
        try:
          guess=int(input(f"guess a number Between 1 to {n}:"))
        except:
            print("\nEnter a valid Number!")
            continue
        if guess==number:
            print("\ncongrats! you guess correct number\n")
            print(f"your score is :{score}")
            break
        elif guess>number:
            print("\n📈Too high!")
        else:
            print("\n📉Too Low")

        chances-=1
        score-=20
        print(f"⏳Chances left:{chances}")
    if chances==0:
        print(f"\nYOU LOST!, Number is {number}")

    play_again=input("you want to play more:(yes,no)?").lower()

    if play_again!="yes":
        print("Thanks for playing!")
        break
