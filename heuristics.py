# ============================================================
# heuristics.py
# Heuristic functions for the 8-puzzle.
# Both estimate the number of moves still needed to reach the goal
# and never overestimate it (admissible).
# ============================================================

from state import GOAL   # the goal state, defined in state.py

# Goal position of every tile, e.g. GOAL_POSITION[7] = 7
# (calculated once, so we don't have to search the goal every time)
GOAL_POSITION = {tile: index for index, tile in enumerate(GOAL)}


def hamming(state):
    """
    Input:    state - tuple of 9 numbers (0 = empty field)
    Output:   number of tiles that are not on their goal position
    Function: Heuristic h1 (misplaced tiles). The empty field is not counted.
    Cost:     O(1) - one comparison for each of the 9 fields
    """
    count = 0                                       # number of wrong tiles
    for i in range(9):                              # go through all 9 fields
        if state[i] != 0 and state[i] != GOAL[i]:   # real tile and in the wrong place?
            count += 1                              # -> count it
    return count                                    # every wrong tile needs >= 1 move


def manhattan(state):
    """
    Input:    state - tuple of 9 numbers (0 = empty field)
    Output:   sum of the Manhattan distances of all tiles to their goal positions
    Function: Heuristic h2. For every tile: |row difference| + |column difference|.
              The empty field is not counted.
    Cost:     O(1) - 9 fields, but a bit more work per field than hamming()
              (divmod, dictionary lookup, two abs())
    """
    total = 0                                          # sum of all distances
    for i, tile in enumerate(state):                   # i = position, tile = number on it
        if tile == 0:
            continue                                   # skip the empty field
        row, col = divmod(i, 3)                        # current position
        goal_row, goal_col = divmod(GOAL_POSITION[tile], 3)   # goal position
        total += abs(row - goal_row) + abs(col - goal_col)    # steps up/down + left/right
    return total                                       # minimum moves if tiles could overlap


# ------------------------------------------------------------
# Tests: only run when this file is started directly
# ------------------------------------------------------------
if __name__ == "__main__":
    from state import random_state, successors   # helpers only needed for the tests

    start = (7, 2, 4, 5, 0, 6, 8, 3, 1)          # example start state from the slides
    print("Start state from the slides: hamming =", hamming(start),
          ", manhattan =", manhattan(start))     # both values for the start state

    print("Goal state: hamming =", hamming(GOAL),
          ", manhattan =", manhattan(GOAL))      # must both be 0 at the goal

    one_move = successors(GOAL)[0]   # one move away from the goal
    print("One move from the goal: hamming =", hamming(one_move),
          ", manhattan =", manhattan(one_move))  # must both be 1

    # Manhattan should always be >= Hamming
    # (a wrong tile is always at least 1 step away)
    ok = True                                    # stays True if no counterexample is found
    for _ in range(1000):                        # test 1000 random states
        s = random_state()                       # new random puzzle
        if manhattan(s) < hamming(s):            # this should never happen
            ok = False                           # -> mark the test as failed
    print("Manhattan >= Hamming for 1000 random states:", ok)   # print the result
