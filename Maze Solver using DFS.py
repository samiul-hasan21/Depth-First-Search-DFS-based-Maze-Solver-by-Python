class MazeAgent:
    def __init__(self, maze, start, goal):
        self.maze = maze
        self.start = start
        self.goal = goal
        self.rows = len(maze)
        self.cols = len(maze[0])
        self.visited = set()
        self.path = []

    def is_valid(self, x, y):
        return (
            0 <= x < self.rows and
            0 <= y < self.cols and
            self.maze[x][y] == 0 and
            (x, y) not in self.visited
        )

    def dfs(self, x, y):
        if (x, y) == self.goal:
            self.path.append((x, y))
            return True

        self.visited.add((x, y))
        self.path.append((x, y))

        for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            nx, ny = x + dx, y + dy
            if self.is_valid(nx, ny):
                if self.dfs(nx, ny):
                    return True

        self.path.pop()
        return False

    def find_path(self):
        if self.dfs(*self.start):
            return self.path
        else:
            return None


# Define the maze: 0 = free path, 1 = wall
maze = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
]

start = (0, 0)
goal = (4, 4)

agent = MazeAgent(maze, start, goal)
solution = agent.find_path()

if solution:
    print("Path found:")
    print(solution)
else:
    print("No path found.")
