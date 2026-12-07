
# Forward Chaining Algorithm

# Initial facts
facts = {
    ("American", "Robert"),
    ("Enemy", "A", "America"),
    ("Owns", "A", "M1"),
    ("Missile", "M1")
}

# Forward Chaining
def forward_chaining():

    while True:
        new_facts = set()

        # Rule 1: Enemy -> Hostile
        for f in facts:
            if f[0] == "Enemy":
                new_facts.add(("Hostile", f[1]))

        # Rule 2: Missile -> Weapon
        for f in facts:
            if f[0] == "Missile":
                new_facts.add(("Weapon", f[1]))

        # Rule 3: Owns and Missile -> Sells
        for a in facts:
            for b in facts:
                if (a[0] == "Owns" and
                    b[0] == "Missile" and
                    a[1] == "A" and a[2] == b[1]):

                    new_facts.add(
                        ("Sells", "Robert", b[1], "A")
                    )

        # Rule 4: American and Weapon and Sells and Hostile
        for a in facts:
            for b in facts:
                for c in facts:
                    for d in facts:

                        if (a[0] == "American" and
                            b[0] == "Weapon" and
                            c[0] == "Sells" and
                            d[0] == "Hostile" and
                            a[1] == c[1] and
                            b[1] == c[2] and
                            c[3] == d[1]):

                            new_facts.add(
                                ("Criminal", a[1])
                            )

        # Remove already known facts
        new_facts = new_facts - facts

        if not new_facts:
            break

        for f in new_facts:
            print("New Fact:", f)

        facts.update(new_facts)

    # Check query
    if ("Criminal", "Robert") in facts:
        print("\nRobert is a Criminal")
        print("Query Proved!")
    else:
        print("\nQuery Not Proved")


# Main
forward_chaining()

OUTPUT:
New Fact: ('Hostile', 'A')
New Fact: ('Weapon', 'M1')
New Fact: ('Sells', 'Robert', 'M1', 'A')
New Fact: ('Criminal', 'Robert')

Robert is a Criminal
Query Proved!

