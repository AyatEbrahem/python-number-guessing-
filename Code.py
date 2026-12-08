
secret_number = 8
count = 0
limit = 3

print("Welcome to Ayat's Guessing Game! 🤩")

while count < limit:
    guess = int(input("Guess A Number 1 to 10: "))
    count += 1

    if guess == secret_number:
        print("Well Done! The Number Is Correct ")
        break

    elif guess < secret_number:
        if count < limit:
            print("The Number Is Higher. Try Again!")

    else:
        if count < limit:
            print("The Number Is Lower. Try Again!")

    if count == limit:
        print("Game Over!")
