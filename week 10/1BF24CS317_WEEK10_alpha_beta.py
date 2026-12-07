
# Alpha-Beta Pruning Algorithm

# Game tree from the given example
tree = [
    [
        [10, 9],
        [14, 18]
    ],
    [
        [5, 4],
        [50, 3]
    ]
]


def alpha_beta(node, depth, alpha, beta, maximizing):

    # If leaf node
    if isinstance(node, int):
        return node

    if maximizing:
        value = float('-inf')

        for child in node:
            value = max(value, alpha_beta(
                child, depth + 1, alpha, beta, False
            ))

            alpha = max(alpha, value)

            if alpha >= beta:
                print("Pruned:", node[node.index(child)+1:])
                break

        return value

    else:
        value = float('inf')

        for child in node:
            value = min(value, alpha_beta(
                child, depth + 1, alpha, beta, True
            ))

            beta = min(beta, value)

            if beta <= alpha:
                print("Pruned:", node[node.index(child)+1:])
                break

        return value


# Main
result = alpha_beta(
    tree, 0,
    float('-inf'),
    float('inf'),
    True
)

print("\nOptimal Value:", result)

OUTPUT:

Pruned: [18]
Pruned: [[50, 3]]

Optimal Value: 10
