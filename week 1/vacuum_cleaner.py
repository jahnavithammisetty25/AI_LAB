
def vacuum_cleaner(location, room_A, room_B):

    print("Initial State:")
    print("Room A:", room_A)
    print("Room B:", room_B)

    while room_A == "Dirty" or room_B == "Dirty":

        if location == "A":
            if room_A == "Dirty":
                print("Suck dirt from Room A")
                room_A = "Clean"
            else:
                print("Move Right to Room B")
                location = "B"

        else:
            if room_B == "Dirty":
                print("Suck dirt from Room B")
                room_B = "Clean"
            else:
                print("Move Left to Room A")
                location = "A"

    print("\nBoth rooms are clean!")
    print("Room A:", room_A)
    print("Room B:", room_B)


vacuum_cleaner("A", "Dirty", "Dirty")

OUTPUT:

Initial State:
Room A: Dirty
Room B: Dirty
Suck dirt from Room A
Move Right to Room B
Suck dirt from Room B

Both rooms are clean!
Room A: Clean
Room B: Clean
