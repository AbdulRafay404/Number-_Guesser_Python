import random

print("======== Number Guessing Game ========")

# Step 1: Choose Difficulty Level
while True:

    print("\nChoose your difficulty:")
    print("1. Easy (Range 1-50, Attempts: 10)")
    print("2. Medium (Range 1-100, Attempts: 7)")
    print("3. Hard (Range 1-150, Attempts: 5)")
    print("4. Extreme (Range 1-200, Attempts: 3)")
    print("5. Unbearable (Range 1-300, Attempts: 2)")

    try:
        choice = int(input("\nEnter Your Choice (1,2,3,4,5): "))

        if 1 <= choice <= 5:
            break
        else:
            print("Invalid Choice! Please choose 1, 2, 3, 4, or 5.")

    except ValueError:
        print("Invalid Input! Please enter a number.")


# Step 2: Set Game Variables

if choice == 1:
    start, end, max_attempt = 1, 50, 10

elif choice == 2:
    start, end, max_attempt = 1, 100, 7

elif choice == 3:
    start, end, max_attempt = 1, 150, 5

elif choice == 4:
    start, end, max_attempt = 1, 200, 3

else:
    start, end, max_attempt = 1, 300, 2


# Generate Random Number

number = random.randint(start, end)

attempts = 0


print("\nThe game has started!")
print(f"Guess a number between {start} and {end}.")
print(f"You have {max_attempt} attempts.\n")


# Step 3: Main Gameplay Loop

while True:

    try:
        guess = int(input("Guess The Number: "))

    except ValueError:
        print("Please enter a number.")
        continue


    # Check if guess is inside the range

    if guess < start or guess > end:
        print(f"Your guess is not in the limit. Choose between {start} and {end}.")
        continue


    # Increase attempt count

    attempts += 1


    # Check if correct

    if guess == number:
        print("\nCorrect! You Won!")
        print("Attempts:", attempts)
        break


    # Check if attempts are finished

    if attempts == max_attempt:
        print("\nMaximum attempts reached!")
        print("The correct number was:", number)
        break


    # Give hints

    if guess < number:
        print("Too Low!\n")

    elif guess > number:
        print("Too High!\n")