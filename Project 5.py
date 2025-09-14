def main():
    choice = play_game()
    while True:
        if choice == "1":
            choice = enter_porch()
        elif choice == "2":
            choice = enter_entryway()
        elif choice == "3":
            choice = enter_kitchen()
        elif choice == "4":
            choice = enter_diningroom()
        elif choice == "5":
            choice = enter_livingroom()
        elif choice == "6":
            choice = enter_hallway()
        elif choice == "7":
            choice = enter_Library()
        elif choice == "7a":
            choice = enter_storageroom()
        elif choice == "8":
            choice = enter_spareroom()
        elif choice == "9":
            choice = enter_bedroom()
        else:
            break
    print("Thanks for playing!\nGOODBYE!")

inventory = []

def play_game():
    print("""
    Hello and welcome to the Adventure House!
    In each room, you will be told which directions you can go.
    You can move N (north), S (south), E (east), or W (west) by
    typing the upper or lower case letter.
    The goal is to find the 4 pieces of a map scattered around the house. Upon finding the fourth piece, the game will complete.
    Type 'Q' to end the program.
    Type 'S' to start the game!""")
    while True:
        choice = input("Enter your choice\n>> ").upper()
        if choice in ["S", "Q"]:
            break
        else:
            print("Please enter a valid choice: 'S' or 'Q'\n")
    if choice == "S":
        return "1"
    else:
        return "Q"       

def print_room_header(room):
    line = '=' * 25
    print(f"\n{line}{room}{line}")

def collect_item(item):
    if item not in inventory:
        inventory.append(item)
        print(f"You have collected a map piece.")
        game_complete()

def game_complete():
    if len(inventory) == 4:
        print("Congratulations! You have successfully collected all map pieces and completed the game!")
        exit()

# Room functions are unchanged except for ensuring collect_item is called correctly
def enter_porch():
    print_room_header("Porch")
    print("""
    You are on the porch of a frightening looking house.
    The windows are broken. It's a dark and stormy night.
    You can go N into the house. If you dare.\n
    Your options:
    Press 'N' to enter the house
    Press 'Q' to quit the game\n""")
    while True:
        choice = input("Enter your choice\n>> ").upper()
        if choice in ["N", "Q"]:
            break
        else:
            print("Please enter a valid choice\n")
    if choice == "N":
        return "2"
    else:
        return "Q"   

def enter_entryway():
    print_room_header("Entryway")
    print("""
    You are in the entryway of the house. There are cobwebs in the corner.
    You feel a sense of dread.
    There is a passageway to the N and another to the E.
    The porch is behind you to the S.\n""")
    while True:
        choice = input("Which direction?\n>> ").upper()
        if choice in ["Q", "N", "S", "E"]:
            break
        else:
            print("You can't go that way.\n")
    if choice == "N":
        return "3"
    elif choice == "S":
        return "1"
    elif choice == "E":
        return "5"
    else:
        return "Q"

def enter_kitchen():
    print_room_header("Kitchen")
    print("""
    You are in the kitchen.
    All the surfaces are covered with pots, pans, pieces of food, and pools of
    blood.
    You think you hear something up the stairs that go up the west side of the
    room.
    It's like a scraping noise, like something being dragged along the floor.
    You can go to the S, E, oe up to the second floor using U.\n""")
    while True:
        choice = input("Which direction?\n>> ").upper()
        if choice in ["Q", "S","E","U"]:
            break
        else:
            print("You can't go that way.\n")
    if choice == "S":
        return "2"
    elif choice == "E":
        return "4"
    elif choice == "U":
        return "6"
    else:
        return "Q"

def enter_diningroom():
    print_room_header("Dining Room")
    print("""
    You are in the dining room.
    There is a large table with chairs surrounding it.
    On a platter in the middle of the table there is a map piece, almost like someone wanted you to find it.
    You can go S or W.
    Or you can pick up the map piece with P\n""")
    while True:
        choice = input("Which direction?\n>> ").upper()
        if choice in ["Q", "S", "W", "P"]:
            break
        else:
            print("You can't go that way.\n")
    if choice == "S":
        return "5"
    elif choice == "W":
        return "3"
    elif choice == "P":
        collect_item("Map Piece 1")
        return "4" 
    else:
        return "Q"

def enter_livingroom():
    print_room_header("Living Room")
    print("""
    You are in a living room. There are couches, chairs, and small tables.
    Everything is covered in dust and spider webs.
    There is a map piece held onto the TV with a piece of tape.
    You hear a crashing noise in another room.
    You can also pick up the map piece with P.
    You can go N or W.\n""")
    while True:
        choice = input("Which direction?\n>> ").upper()
        if choice in ["Q", "N", "W","P"]:
            break
        else:
            print("You can't go that way.\n")
    if choice == "N":
        return "4"
    elif choice == "P":
        collect_item("Map Piece 2")
        return "5"
    elif choice == "W":
        return "2"
    else:
        return "Q"

def enter_hallway():
    print_room_header("Hallway")
    print("""
    At the top of the stairs, ou enter the upper hallway of the house.
    As you face the East wall, you see three doorways.
    You can enter the room on the left by typing L.
    You can enter the room in the middle by typing M.
    You can enter the room on the right by typing R.
    Or you can return back to the kitchen by typing D.\n""")
    while True:
        choice = input ("Which direction do you want to go?\n>> ").upper()
        if choice in ["Q", "L","M","R","D"]:
            break
        else:
            print("You can't go that way.\n")
    if choice == "L":
        return "7"
    if choice == "M":
        return "8"
    if choice == "R":
        return "9"
    if choice == "D":
        return "3"
    else:
        return "Q"

def enter_Library():
    print_room_header("Library")
    print("""
    As you enter the library you see the rows of book shelves, decorated with leather bound covers.
    Everyting covered with a think layer of dust it looks like no one's been here in forever. There is a torn map piece on a desk in the middle of the room.
    You can enter the other room on the East end by typing E.
    You can also pick up the map piece with P.
    Or you can return back to the hallway by typing W\n""")
    while True:
        choice = input ("Which direction do you want to go?\n>> ").upper()
        if choice in ["Q", "E","W","P"]:
            break
        else:
            print("You can't go that way.\n")
    if choice == "E":
        return "7a"
    elif choice == "P":
        collect_item("Map Piece 3")
        return "7"
    if choice == "W":
        return "6"
    else:
        return "Q"

def enter_storageroom():
    print_room_header("Storage Room")
    print("""
    As the door slowly creeps open there is a slight mildew smell spilling from the room.
    You see several small boxes taped shut with various lables on them, and a small fading light bulb with a pull chain.
    You can enter the room on the South by typing S.
    Or you can enter the door on the West wall by typing W.\n""")
    while True:
        choice = input ("Which direction do you want to go?\n>> ").upper()
        if choice in ["Q", "S","W"]:
            break
        else:
            print("You can't go that way.\n")
    if choice == "S":
        return "8"
    if choice == "W":
        return "7"
    else:
        return "Q"

def enter_spareroom():
    print_room_header("Spare Room")
    print("""
    You enter the new room and are met by a mostly empty carpted room.
    You can see the outline from where furniture used to sit on the floor, and pictures hung on the wall.
    You can enter the room on the West by typing W.
    Or you can enter the room on the North by typing N.\n""")
    while True:
        choice = input ("Which direction do you want to go?\n>> ").upper()
        if choice in ["Q", "W","N"]:
            break
        else:
            print("You can't go that way.\n")
    if choice == "W":
        return "6"
    if choice == "N":
        return "7a"
    else:
        return "Q"

def enter_bedroom():
    print_room_header("Bedroom")
    print("""
    You enter the bedroom, and see papers scattered every where.
    The room is a absolute mess.
    Pinned to the wall with a thumb tack you see a map piece.
    You can also pick up the map piece with P.
    you can return back to the hallway by typing W.\n""")
    while True:
        choice = input ("Which direction do you want to go?\n>> ").upper()
        if choice in ["Q", "W","P"]:
            break
        else:
            print("You can't go that way.\n")
    if choice == "W":
        choice = "6"
    elif choice == "P":
        collect_item("Map Piece 4")
        return "9"
    else:
        return "Q"
main()