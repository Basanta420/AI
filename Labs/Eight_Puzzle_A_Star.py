import numpy as np
import heapq

class EightPuzzle_Heuristic:
    def __init__(self, board, parent=None, move=None, g=0, h=0):
        self.board = board
        self.parent = parent
        self.move = move
        self.g = g  # Cost to reach this state (steps from the initial state)
        self.h = h  # Heuristic (Manhattan Distance)
        self.f = g + h  # Total cost (f = g + h)
        self.blank = self.find_blank()

    # Function to find the position of the blank tile (0)
    def find_blank(self):
        for i, row in enumerate(self.board):
            for j, val in enumerate(row):
                if val == 0:
                    return (i, j)

    # Function to calculate Manhattan distance (heuristic)
    def manhattan_distance(self, goal):
        distance = 0
        for i in range(3):
            for j in range(3):
                val = self.board[i][j]
                if val != 0:
                    goal_pos = np.argwhere(goal == val)[0]
                    distance += abs(i - goal_pos[0]) + abs(j - goal_pos[1])
        return distance

    # Successor function to find valid successor states
    def successor(self, goal):
        successors = []
        x, y = self.find_blank()

        # Possible moves: up, down, left, right
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dx, dy in directions:
            new_x, new_y = x + dx, y + dy
            if 0 <= new_x < 3 and 0 <= new_y < 3:
                # Create a new board by swapping the blank tile with the adjacent tile
                new_board = self.board.copy()
                new_board[x, y], new_board[new_x, new_y] = new_board[new_x, new_y], new_board[x, y]
                move = (new_x, new_y)  # Move made
                g = self.g + 1  # Cost to reach the new state (1 step more)
                h = self.manhattan_distance(goal)  # Heuristic cost
                successors.append(EightPuzzle_Heuristic(new_board, self, move, g, h))

        return successors

    # Function to check if the current board is the goal state
    def is_goal(self, goal):
        return np.array_equal(self.board, goal)

    # A* to find the solution
    def a_star(self, initial, goal):
        # Priority queue for A* (min-heap based on f(n))
        open_list = []
        heapq.heappush(open_list, (self.f, self))  # (f(n), state)
        visited = set()  # To keep track of visited states
        visited.add(tuple(initial.flatten()))  # Add the initial state to visited

        state_count = 0  # Count the number of states evaluated

        while open_list:
            # Get the state with the lowest f(n) from the priority queue
            _, state = heapq.heappop(open_list)
            state_count += 1

            # Check if we've reached the goal
            if state.is_goal(goal):
                solution = []
                while state.parent is not None:
                    solution.append(state.move)
                    state = state.parent
                return solution[::-1], state_count  # Reverse the path to get the correct order

            # Add successors to the open list (priority queue)
            for succ in state.successor(goal):
                # Convert board to tuple to use as a set element (since lists are unhashable)
                if tuple(succ.board.flatten()) not in visited:
                    visited.add(tuple(succ.board.flatten()))
                    heapq.heappush(open_list, (succ.f, succ))  # Push to heap with f(n) as the priority

        return None, state_count  # No solution found

    # Define the comparison operator to support priority queue (min-heap)
    def __lt__(self, other):
        return self.f < other.f  # Compare based on f(n)

# Main function to execute the A* search
if __name__ == "__main__":
    initial_state = np.array([[1, 2, 3], [6, 4, 5], [7, 8, 0]])  #  initial state
    goal_state = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 0]])      # Goal state

    puzzle = EightPuzzle_Heuristic(initial_state)  # Create an instance of the puzzle class
    solution, states_evaluated = puzzle.a_star(initial_state, goal_state)

    if solution is None:
        print("No solution exists.")
    else:
        print(f"Solution found in {states_evaluated} states!")
        print("Moves to solve the puzzle:")
        for move in solution:
            print(f'Move blank tile to {move}')
