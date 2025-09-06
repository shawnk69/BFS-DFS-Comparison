import time
from collections import deque

def bfs(maze, start, end):
    queue = deque([(start, [])])
    visited = set()

    while queue:
        current, path = queue.popleft()
        if current == end:
            return path + [current]
        if current in visited:
            continue
        visited.add(current)
        row, col = current
        neighbors = [(row-1, col), (row+1, col), (row, col-1), (row, col+1)]
        neighbors = [(r, c) for r, c in neighbors if 0 <= r < len(
            maze) and 0 <= c < len(maze[0]) and maze[r][c] != 1]
        queue.extend((neighbor, path + [current]) for neighbor in neighbors)

if __name__ == "__main__":
    start_point = (0, 0)
    end_point = (19, 19)

    maze = []

    start_time = time.time()
    bfs_path = bfs(maze, start_point, end_point)
    bfs_time = time.time() - start_time

    print("\nBFS Path:")
    print(bfs_path)
    print(f"BFS Steps: {len(bfs_path) - 1}")
    print(f"BFS Time: {bfs_time:.6f} seconds")




