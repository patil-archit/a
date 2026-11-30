depth = int(input("Please Enter the depth of the Tree: "))
n = 2**depth
Tree = [0]*n
print("Please Enter", n, "tree leaf nodes")
for i in range(n):
    Tree[i] = int(input())
def alpha_beta_pruning(node, alpha, beta, depth, turn):
    if depth == 0:
        return Tree[node]
    if turn:
        best = -999
        for i in range(2):
            val = alpha_beta_pruning(2*node+i, alpha, beta, depth-1, False)
            best = max(best, val)
            alpha = max(alpha, best)
            if(beta <= alpha):
                break
        return best
    else:
        best = 999
        for i in range(2):
            val = alpha_beta_pruning(2*node+i, alpha, beta, depth-1, True)
            best = min(best, val)
            beta = min(beta, best)
            if(beta <= alpha):
                break
        return best
result = alpha_beta_pruning(0, -999, 999, depth, True)
print("The optimal answer is: ", result)