
# First Order Logic Resolution

# Literal format: (negation, predicate, arguments)

def substitute(literal, sub):
    neg, pred, args = literal

    args = tuple(sub.get(x, x) for x in args)

    return (neg, pred, args)


def unify(a, b):
    sub = {}

    for x, y in zip(a, b):

        if x in ["x", "y", "z"]:
            sub[x] = y

        elif y in ["x", "y", "z"]:
            sub[y] = x

        elif x != y:
            return None

    return sub


def resolve(c1, c2):

    for l1 in c1:
        for l2 in c2:

            if l1[0] != l2[0] and l1[1] == l2[1]:

                sub = unify(l1[2], l2[2])

                if sub is not None:

                    result = []

                    for lit in c1 + c2:
                        if lit != l1 and lit != l2:
                            result.append(substitute(lit, sub))

                    return result, sub

    return None, None


def show(clause):
    if not clause:
        return "EMPTY CLAUSE"

    return " OR ".join(
        ("NOT " if neg else "") +
        pred + "(" + ",".join(args) + ")"
        for neg, pred, args in clause
    )


# Knowledge Base in CNF

C1 = [(True, "Food", ("x",)),
      (False, "Likes", ("John", "x"))]

C2 = [(True, "Eats", ("x", "y")),
      (True, "NotKilled", ("x",)),
      (False, "Food", ("y",))]

C3 = [(False, "Eats", ("Anil", "Peanuts"))]

C4 = [(False, "Alive", ("x",)),
      (False, "NotKilled", ("x",))]

C5 = [(False, "Alive", ("Anil",))]

# Negation of query
C6 = [(True, "Likes", ("John", "Peanuts"))]


print("Resolution Proof:\n")

# Step 1: Resolve John likes food with negated query
r1, s1 = resolve(C1, C6)
print("Step 1:", show(r1), "Substitution:", s1)

# Step 2: Resolve eating rule with Anil eats peanuts
r2, s2 = resolve(C2, C3)
print("Step 2:", show(r2), "Substitution:", s2)

# Step 3: Resolve alive rule with Anil is alive
r3, s3 = resolve(C4, C5)
print("Step 3:", show(r3), "Substitution:", s3)

# Step 4: Resolve Step 2 and Step 3
r4, s4 = resolve(r2, r3)
print("Step 4:", show(r4), "Substitution:", s4)

# Step 5: Resolve Step 1 and Step 4
r5, s5 = resolve(r1, r4)
print("Step 5:", show(r5))

if r5 == []:
    print("\nQuery Proved Successfully!")
    print("KB entails Likes(John, Peanuts)")
else:
    print("\nQuery not proved")

OUTPUT:

Resolution Proof:

Step 1: NOT Food(Peanuts)
Step 2: NOT NotKilled(Anil) OR Food(Peanuts)
Step 3: NOT NotKilled(Anil)
Step 4: Food(Peanuts)
Step 5: EMPTY CLAUSE

Query Proved Successfully!
KB entails Likes(John, Peanuts)
