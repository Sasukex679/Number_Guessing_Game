import random 
print("🎮 Welcome to the Number Guessing Game! ⭐")

#Genrate random number between 1 to 100
secret_number = random.randint(1,100)
attempts = 0

while True:
    try:
        guess = int(input("Enter your guess (1 - 100): "))
        attempts += 1

        if guess < secret_number:
            print("📉 Too Low! Try Again. ")
        elif guess > secret_number:
            print("📈 Too high! Try again")
        else:
            print(f"🎊 Congartulations! You Gusses the number in {attempts} attempts 🎉")
            break
    
    except ValueError:
        print("❌ Please enter valid integer")

