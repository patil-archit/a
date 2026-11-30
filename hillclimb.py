def func(x):
    return -(x-3)**2+10
def hillclimb(start):
    step = 0.01
    iter = 1000
    x = start
    for i in range(iter):
        cur = func(x)
        left = func(x-step)
        right = func(x+step)
        if(cur < left and left >= right):
            x = x-step
        elif(cur < right):
            x = x+step
        else:
            break
    return x, func(x)
start = float(input("Enter the starting position:"))
x, result = hillclimb(start)
print("The position is:", x)
print("The value is:", result)