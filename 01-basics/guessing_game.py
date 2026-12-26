import random
def guess():
    num = random.randint(1,100)
    attempts = 0
    while True:
        guess = int(input("enter number:").strip())
        if num == guess:
            print("You've guessed it.")
            break
        elif guess > num:
            print("Too high.")
        elif guess < num:
            print("Too low.")
        else:
            print("please give a number as input or please a number in a given range")
        attempts += 1
    print(f"You've guessed it in {attempts} attempts.")


if __name__ == "__main__":
    guess()
