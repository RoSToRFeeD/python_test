
import random as rd


def guess_number():
    """A console game where you guess a number from 1 to 100."""

    while True:
        attempts = 5
        random_number = rd.randint(1, 100)

        while attempts > 0:
            guessed_number = int(input("Enter a number: "))

            if random_number == guessed_number:
                print("You won!")
                break

            elif random_number > guessed_number:
                print("The number is bigger")
            else:
                print("The number is smaller")

            attempts -= 1
            print(f"Attempts left: {attempts}")

        if attempts == 0:
            print(f"You lose! The correct number was {random_number}.")

        checkout = input("Play again? (yes/no): ").strip().lower()

        if checkout != "yes":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    guess_number()


