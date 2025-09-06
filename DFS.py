import time

def dfs(maze, start, end):
    stack = [(start, [])]
    visited = set()

    while stack:
        current, path = stack.pop()
        if current == end:
            return path + [current]
        if current in visited:
            continue
        visited.add(current)
        row, col = current
        neighbors = [(row-1, col), (row+1, col), (row, col-1), (row, col+1)]
        neighbors = [(r, c) for r, c in neighbors if 0 <= r < len(
            maze) and 0 <= c < len(maze[0]) and maze[r][c] != 1]
        stack.extend((neighbor, path + [current]) for neighbor in neighbors)

if __name__ == "__main__":
    start_point = (0, 0)
    end_point = (19, 19)

    maze = []

    start_time = time.time()
    dfs_path = dfs(maze, start_point, end_point)
    dfs_time = time.time() - start_time

    print("\nDFS Path:")
    print(dfs_path)
    print(f"DFS Steps: {len(dfs_path) - 1}")
    print(f"DFS Time: {dfs_time:.6f} seconds")


