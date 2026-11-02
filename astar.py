# ============================================================
# astar.py
# A* search for the 8-puzzle.
# The heuristic is passed as a parameter, so the same search
# can be used with different heuristics.
# ============================================================

import heapq                       # priority queue: always gives back the smallest entry
from state import GOAL, successors   # goal state and move generator from state.py


def reconstruct_path(parent, state):
    """
    Input:    parent - dictionary {state: previous state}
              state  - the goal state that was reached
    Output:   list of states from the start state to the goal state
    Function: Follows the parent links backwards from the goal to the start
              and then reverses the list.
    Cost:     O(d) - d = length of the solution
    """
    path = []                      # collects the states (goal first)
    while state is not None:       # the start state has parent None -> stop there
        path.append(state)         # add current state
        state = parent[state]      # go one step back
    path.reverse()                 # turn around: now start -> goal
    return path                    # the full solution path


def astar(start, heuristic):
    """
    Input:    start     - start state (tuple of 9 numbers), must be solvable
              heuristic - function that estimates the remaining moves for a state
    Output:   (path, expanded)
              path     - list of states from start to goal (None if no solution)
              expanded - number of expanded nodes (measure for memory effort)
    Function: Always expands the state with the lowest f = g + h, where
              g = moves made so far and h = estimated moves still needed.
    Cost:     Time O(N log N), memory O(N), where N = number of generated nodes.
              Worst case O(b^d), limited by the 181,440 reachable states.
              With a heuristic it is about O((b*)^d), b* = effective branching factor.
    """
    counter = 0                     # tie-breaker: if f is equal, the older entry comes first
    frontier = [(heuristic(start), counter, start)]   # waiting list: (f, counter, state)
    g = {start: 0}                  # cheapest known number of moves to each state
    parent = {start: None}          # where each state was reached from
    visited = set()                 # states that are already expanded
    expanded = 0                    # counts how many states we expanded

    while frontier:                 # as long as there are states left to look at
        f, _, state = heapq.heappop(frontier)    # state with the lowest f

        if state in visited:        # already expanded via a shorter way -> skip
            continue

        if state == GOAL:           # goal reached
            return reconstruct_path(parent, state), expanded   # return solution + node count

        visited.add(state)          # expand this state
        expanded += 1               # one more expanded node

        for nxt in successors(state):            # look at every neighbour state
            new_g = g[state] + 1    # every move costs 1
            if nxt not in g or new_g < g[nxt]:   # new or shorter way found
                g[nxt] = new_g                   # remember the new cost
                parent[nxt] = state              # remember where we came from
                counter += 1                     # next tie-breaker number
                # put the neighbour in the waiting list with f = g + h
                heapq.heappush(frontier, (new_g + heuristic(nxt), counter, nxt))

    return None, expanded           # frontier empty -> no solution


# ------------------------------------------------------------
# Tests: only run when this file is started directly
# ------------------------------------------------------------
if __name__ == "__main__":
    from state import show                      # to print states as a grid
    from heuristics import hamming, manhattan   # the two heuristics to compare

    start = (7, 2, 4, 5, 0, 6, 8, 3, 1)         # example start state from the slides

    for name, h in [("Hamming", hamming), ("Manhattan", manhattan)]:   # try both heuristics
        path, expanded = astar(start, h)        # solve the puzzle
        # moves = states in the path minus 1 (the start state is no move)
        print(name, "-> moves:", len(path) - 1, ", expanded nodes:", expanded)

    print("\nSolution (Manhattan), first 3 steps:")   # heading
    path, _ = astar(start, manhattan)           # solve again, ignore the node count
    for s in path[:3]:                          # only the first 3 states
        show(s)                                 # print them as a grid
