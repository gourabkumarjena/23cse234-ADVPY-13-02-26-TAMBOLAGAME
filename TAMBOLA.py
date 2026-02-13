import random

numbers = list(range(1, 21))
players = {}
player_count = 5

print("Welcome to 5-Player Tambola")

for i in range(1, player_count + 1):
    name = input("Enter name for Player " + str(i) + ": ")
    ticket = []
    print("Pick 5 unique numbers between 1 and 20")

    while len(ticket) < 5:
        try:
            choice = int(input("Pick number " + str(len(ticket) + 1) + ": "))
            if choice < 1 or choice > 20:
                print("Number must be between 1 and 20")
            elif choice in ticket:
                print("Number already chosen")
            else:
                ticket.append(choice)
        except:
            print("Enter a valid number")

    players[name] = {"ticket": ticket, "marked": []}

print("\nFinal Tickets")
for name in players:
    print(name, ":", players[name]["ticket"])

random.shuffle(numbers)

for num in numbers:
    input("\nPress Enter to draw number")
    print("Number Drawn:", num)

    for name in players:
        if num in players[name]["ticket"] and num not in players[name]["marked"]:
            players[name]["marked"].append(num)
            print(name, "matched", num)
        else:
            print(name, "no match")

    print("\nCurrent Status")
    for name in players:
        print(name, players[name]["marked"])

    winners = []
    for name in players:
        if len(players[name]["marked"]) == 5:
            winners.append(name)

    if len(winners) > 0:
        print("\nEarly Five Winner")
        for w in winners:
            print(w)
        break

print("\nGame Over")
