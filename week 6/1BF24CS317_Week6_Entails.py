
from itertools import product

# Knowledge Base
def KB(P, Q, R):
    return ((not Q or P) and
            (not P or not Q) and
            (Q or R))


# Check entailment
def entails(query):

    for P, Q, R in product([True, False], repeat=3):

        if KB(P, Q, R):
            if not query(P, Q, R):
                return False

    return True


# Three queries
q1 = lambda P, Q, R: R
q2 = lambda P, Q, R: (not R or P)
q3 = lambda P, Q, R: (not Q or R)


# Results
print("KB entails R:", entails(q1))
print("KB entails R -> P:", entails(q2))
print("KB entails Q -> R:", entails(q3))


OUTPUT:
KB entails R: True
KB entails R -> P: False
KB entails Q -> R: True

