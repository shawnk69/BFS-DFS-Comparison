import random

class MazeGenerator:
    def __init__(self, rows, cols, start, end):
        self.rows = rows
        self.cols = cols
        self.start = start
        self.end = end
        self.maze = self.generate_maze()

    def generate_maze(self):
        maze = [[0] * self.cols for _ in range(self.rows)]
        # wall thickness adjustments
        for _ in range(self.rows * self.cols // 4):
            row, col = random.randint(
                0, self.rows - 1), random.randint(0, self.cols - 1)
            maze[row][col] = 1
        maze[self.start[0]][self.start[1]] = 'S'
        maze[self.end[0]][self.end[1]] = 'E'
        return maze

def print_maze(maze):
    for row in maze:
        print(row)

if __name__ == "__main__":
    start_point = (0, 0)
    end_point = (19, 19)

    maze_generator = MazeGenerator(20, 20, start_point, end_point)
    maze = maze_generator.maze

    print("Generated Maze:")
    print_maze(maze)


