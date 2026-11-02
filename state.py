# ============================================================
# state.py
# Representation of the 8-puzzle, move generation,
# random start states and solvability check
# ============================================================

import random  # Python's built-in module for random numbers (used for shuffling)

# Goal state: empty field (0) top left, then 1 to 8
# A state is a tuple of 9 numbers, read row by row:  _ 1 2 / 3 4 5 / 6 7 8
GOAL = (0, 1, 2, 3, 4, 5, 6, 7, 8)


def successors(state):
    """
    Input:    state - tuple of 9 numbers (0 = empty field), read row by row
    Output:   list of all states reachable with exactly one move
    Function: Moves the empty field up, down, left or right,
              as long as it stays inside the 3x3 grid.
    Cost:     O(1) - at most 4 moves, each copies a tuple of 9 numbers
    """
    result = []                         # collects all neighbour states
    empty = state.index(0)              # position of the empty field (0 to 8)
    row, col = divmod(empty, 3)         # position -> row and column (e.g. 4 -> row 1, col 1)

    # The four directions: (row change, column change) = up, down, left, right
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        new_row = row + dr                                  # row after the move
        new_col = col + dc                                  # column after the move
        if 0 <= new_row < 3 and 0 <= new_col < 3:          # still inside the grid?
            new = list(state)                               # changeable copy (tuples can't change)
            swap = new_row * 3 + new_col                    # row, column -> position
            new[empty], new[swap] = new[swap], new[empty]   # swap the two fields
            result.append(tuple(new))                       # back to tuple and store it
    return result                                           # 2, 3 or 4 neighbour states


def show(state):
    """
    Input:    state - tuple of 9 numbers
    Output:   none (prints the puzzle to the terminal)
    Function: Prints the state as a 3x3 grid, the empty field as _
    Cost:     O(1) - always 9 fields
    """
    for i in range(0, 9, 3):                # i = 0, 3, 6 -> start of each row
        row = state[i:i + 3]                # take the 3 numbers of this row
        print(" ".join("_" if x == 0 else str(x) for x in row))   # print row, 0 shown as _
    print()                                 # empty line after the grid


def inversions(state):
    """
    Input:    state - tuple of 9 numbers (0 = empty field)
    Output:   number of inversions (integer)
    Function: Counts all pairs where a bigger number comes before
              a smaller one. The empty field (0) is ignored.
    Cost:     O(n^2) for n tiles; for the 8-puzzle n = 8, so 28 comparisons
    """
    numbers = [x for x in state if x != 0]   # leave out the 0
    count = 0                                # inversion counter
    for i in range(len(numbers)):            # every number ...
        for j in range(i + 1, len(numbers)):  # ... compared with all numbers further back
            if numbers[i] > numbers[j]:      # bigger number before a smaller one?
                count += 1                   # -> that's one inversion
    return count                             # total number of inversions


def is_solvable(state):
    """
    Input:    state - tuple of 9 numbers
    Output:   True if the state is solvable, otherwise False
    Function: A state is solvable if its number of inversions has the
              same parity (even/odd) as the goal state.
    Cost:     O(1) - two inversion counts with 28 comparisons each
    """
    # % 2 gives 0 for even and 1 for odd -> both must be the same
    return inversions(state) % 2 == inversions(GOAL) % 2


def random_state():
    """
    Input:    none
    Output:   a random, solvable state (not equal to the goal)
    Function: Shuffles the numbers 0-8 until the result is solvable.
    Cost:     O(1) on average - half of all arrangements are solvable,
              so about 2 tries are needed
    """
    while True:                     # repeat until we find a good state
        numbers = list(range(9))    # [0, 1, 2, ..., 8]
        random.shuffle(numbers)     # shuffle randomly
        state = tuple(numbers)      # turn the list into a state (tuple)
        if is_solvable(state) and state != GOAL:   # solvable and not already solved?
            return state            # -> use this one


# ------------------------------------------------------------
# Tests: only run when this file is started directly
# (not when another file imports it)
# ------------------------------------------------------------
if __name__ == "__main__":
    start = (7, 2, 4, 5, 0, 6, 8, 3, 1)    # example start state from the lecture slides

    print("Start state from the slides:")   # heading
    show(start)                             # print the start state as a grid

    print("Successors:")                    # heading
    for s in successors(start):             # every state reachable in one move ...
        show(s)                             # ... gets printed

    # The goal has the empty field in a corner -> only 2 possible moves
    print("Number of successors of the goal:", len(successors(GOAL)))

    # Count inversions of the start state and check if it can be solved
    print("Start state:", inversions(start), "inversions, solvable:", is_solvable(start))

    swapped = (0, 2, 1, 3, 4, 5, 6, 7, 8)   # goal with 1 and 2 swapped
    # Swapping two tiles changes the parity -> this one must be unsolvable
    print("1 and 2 swapped:", inversions(swapped), "inversions, solvable:", is_solvable(swapped))

    print("\nA random solvable puzzle:")    # heading
    show(random_state())                    # create and print one random puzzle

    # How many completely random arrangements are solvable? (should be about 50%)
    trials = 10000                          # number of tries
    solvable = 0                            # counter for solvable ones
    for _ in range(trials):                 # repeat 10000 times
        numbers = list(range(9))            # [0, 1, ..., 8]
        random.shuffle(numbers)             # shuffle randomly
        if is_solvable(tuple(numbers)):     # solvable?
            solvable += 1                   # -> count it
    print("Share of solvable random puzzles:", solvable / trials)   # share, about 0.5
