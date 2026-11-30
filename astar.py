import heapq
def heuristic(state, goal):
    h = 0
    for i in range(9):
        if state[i] != 0:
            j = goal.index(state[i])
            x1 = i//3
            x2 = j//3
            y1 = i%3
            y2 = j%3
            h+= abs(x1-x2)+abs(y1-y2)
    return h
def astar(start, goal):
    pq = []
    heapq.heappush(pq, (0, 0, start))
    visited = {}
    parent = {}
    visited[start] = 0
    parent[start] = None
    while(pq):
        f, g, state = heapq.heappop(pq)
        if(state == goal):
            path = []
            while(state != None):
                path.append(state)
                state = parent[state]
            path.reverse()
            return path
        pos = state.index(0)
        x = pos//3
        y = pos%3
        moves = [(-1, 0), (0, -1), (1, 0), (0, 1)]
        for dx, dy in moves:
            nx = x+dx
            ny = y+dy
            if(nx < 3 and nx >= 0 and ny < 3 and ny >= 0):
                newpos = 3*nx+ny
                temp = list(state);
                temp[pos], temp[newpos] = temp[newpos], temp[pos]
                newstate = tuple(temp)
                newg = g+1
                if newstate not in visited or visited[newstate] > newg:
                    visited[newstate] = newg
                    parent[newstate] = state
                    h = heuristic(newstate, goal)
                    heapq.heappush(pq, (h+newg, newg, newstate))
    return None
a = []
print("enter intial state from 0-8:")
for i in range(9):
    a.append(int(input()))
start = tuple(a)
b = []
print("enter final state from 0-8:")
for i in range(9):
    b.append(int(input()))
goal = tuple(b)
path = astar(start, goal)
if path:
    print("Path Found")
    for state in path:
        for i in range(0, 9, 3):
            print(state[i], state[i+1], state[i+2])
        print()
    print("Total Moves: ", len(path)-1)
else:
    print("No path found")

              