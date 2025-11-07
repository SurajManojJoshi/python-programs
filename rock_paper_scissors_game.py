while True:
    print("╔══════════════════════════════════╗")
    print("║     🎯 ROCK • PAPER • SCISSORS   ║")
    print("╚══════════════════════════════════╝")
    choice1 = input("🪨 Rock, 📜 Paper, or ✂️ Scissors? Enter your choice1: ").lower()
    choice2 = input("🪨 Rock, 📜 Paper, or ✂️ Scissors? Enter your choice2: ").lower()
    if choice1=="rock" and choice2=="paper":
        print("Paper wins")
        break
    elif choice1=="rock" and choice2=="scissors":
        print("Rock wins.")
        break
    elif choice1=="paper" and choice2=="scissors":
        print("Paper wins.")
        break
    else:
        text="Both matched once more try!"
        print(text.center("-",50))
        

    


