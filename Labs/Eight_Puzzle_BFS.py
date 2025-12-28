import numpy as np
from collections import deque

class EightPuzzle:
    def __init__(self, board, parent=None, move=None):
        self.board = board
        self.parent = parent
        self.move = move
        self.blank=self.find_blank()
# find blank
    def find_blank(self):
        for i,row in enumerate(self.board):
            for j,val in enumerate(row):
                if val==0:
                    return (i,j)
            # successor func to find next state
    def successors(self):
        successors = []
        x,y = self.find_blank()
        

        # Possible moves: up, down, left, right
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dx, dy in directions:
            new_x, new_y = x + dx, y + dy
            if 0 <= new_x < 3 and 0 <= new_y < 3:
                new_board = self.board.copy()
                new_board[x, y], new_board[new_x, new_y] = new_board[new_x, new_y], new_board[x, y]
                move = (new_x, new_y)  # Move made
                successors.append(EightPuzzle(new_board, self, move))
        
        return successors

    # Function to check if the current board is the goal state
    def is_goal(self, goal):
        return np.array_equal(self.board, goal)

    # BFS to find the solution
    def bfs(self, initial, goal):
        queue = deque([EightPuzzle(initial)])
        visited = set()  # visited states
        visited.add(tuple(initial.flatten()))  # Add the initial state to visited
        
        state_count = 0  # Count the number of states evaluated
        
        while queue:
            state = queue.popleft()
            state_count += 1
            # check for goal
            if state.is_goal(goal):
                solution = []
                while state.parent is not None:
                    solution.append(state.move)
                    state = state.parent
                return solution[::-1], state_count  # Backtracking the order
        
            for succ in state.successors():
               
                if tuple(succ.board.flatten()) not in visited:
                    visited.add(tuple(succ.board.flatten()))
                    queue.append(succ)
        
        return None, state_count  # No solution found


   
if __name__ == "__main__":
    initial_state = np.array([[1, 2, 3], [6, 4, 5], [7, 8, 0]])  # Example initial state
    goal_state = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 0]])      # Goal state

    puzzle = EightPuzzle(initial_state)  
    solution, states_evaluated = puzzle.bfs(initial_state, goal_state)

    if not solution:
        print("No solution exists.")
    else:
        print(f"Solution found in {states_evaluated} states!")
        print("Moves to solve the puzzle:")
        for move in solution:
            print(f'Move blank tile to {move}')
