# ============================================================
# experiment.py
# Main program: solves 100 random puzzles with both heuristics,
# measures expanded nodes and run time, and prints statistics.
# ============================================================

import csv          # to write the results into a CSV file
import random       # random numbers (for the seed)
import statistics   # mean and standard deviation
import time         # to measure the run time

from state import random_state               # creates random solvable puzzles
from heuristics import hamming, manhattan    # the two heuristics
from astar import astar                      # the search algorithm

N_RUNS = 100        # number of random start states
SEED = 42           # fixed seed -> the same 100 puzzles every time

# List of (name, function) pairs, so we can loop over both heuristics
HEURISTICS = [("Hamming", hamming), ("Manhattan", manhattan)]


def run_experiment(n_runs, seed):
    """
    Input:    n_runs - number of random start states
              seed   - seed for the random generator
    Output:   dictionary {heuristic name: {"expanded": [...], "time": [...], "moves": [...]}}
    Function: Creates n_runs random solvable start states and solves each one
              with every heuristic. Measures expanded nodes, run time and
              solution length for every run.
    Cost:     n_runs x 2 calls of astar() - this is where almost all
              of the run time is spent
    """
    random.seed(seed)                                  # makes the "random" puzzles repeatable
    starts = [random_state() for _ in range(n_runs)]   # same puzzles for both heuristics

    # One empty result list per measurement and heuristic
    results = {name: {"expanded": [], "time": [], "moves": []} for name, _ in HEURISTICS}

    for i, start in enumerate(starts, 1):              # i counts from 1 (for the progress output)
        for name, h in HEURISTICS:                     # solve with Hamming, then Manhattan
            t0 = time.perf_counter()                   # start the stopwatch
            path, expanded = astar(start, h)           # solve the puzzle
            duration = time.perf_counter() - t0        # stop the stopwatch -> seconds

            results[name]["expanded"].append(expanded)     # store expanded nodes
            results[name]["time"].append(duration)         # store run time
            results[name]["moves"].append(len(path) - 1)   # store solution length

        print(f"Puzzle {i}/{n_runs} done")   # progress
    return results                           # all measurements


def print_table(results):
    """
    Input:    results - dictionary from run_experiment()
    Output:   none (prints a table to the terminal)
    Function: Calculates mean and standard deviation of expanded nodes
              and run time for every heuristic and prints them.
    Cost:     O(n_runs) per heuristic
    """
    # Table header; <10 = left-aligned 10 wide, >15 = right-aligned 15 wide
    print("\n{:<10} {:>15} {:>15} {:>12} {:>12} {:>10}".format(
        "Heuristic", "Nodes mean", "Nodes std", "Time mean", "Time std", "Moves"))
    for name, r in results.items():              # one table row per heuristic
        # .1f = 1 decimal place, .4f = 4 decimal places
        print("{:<10} {:>15.1f} {:>15.1f} {:>11.4f}s {:>11.4f}s {:>10.1f}".format(
            name,                                                          # heuristic name
            statistics.mean(r["expanded"]), statistics.stdev(r["expanded"]),   # nodes: mean, std
            statistics.mean(r["time"]), statistics.stdev(r["time"]),           # time: mean, std
            statistics.mean(r["moves"])))                                      # average solution length


def save_csv(results, filename):
    """
    Input:    results  - dictionary from run_experiment()
              filename - name of the CSV file
    Output:   none (writes a file)
    Function: Saves all single measurements to a CSV file, so they can be
              used later for the documentation (e.g. in Excel).
    Cost:     O(n_runs) per heuristic - one line per measurement
    """
    with open(filename, "w", newline="") as f:                     # open file for writing
        writer = csv.writer(f)                                     # helper that writes CSV lines
        writer.writerow(["run", "heuristic", "expanded", "time_s", "moves"])   # header line
        for name, r in results.items():                            # for each heuristic ...
            for i in range(len(r["expanded"])):                    # ... and each run
                # one line: run number, heuristic, nodes, time, moves
                writer.writerow([i + 1, name, r["expanded"][i], r["time"][i], r["moves"][i]])


# Start of the program (only when this file is run directly)
if __name__ == "__main__":
    results = run_experiment(N_RUNS, SEED)       # run all 100 x 2 searches

    # Check: both heuristics are admissible, so both must find equally short solutions
    same = results["Hamming"]["moves"] == results["Manhattan"]["moves"]   # compare both lists
    print("\nBoth heuristics found solutions of the same length:", same)

    print_table(results)                         # print the statistics table
    save_csv(results, "results.csv")             # save all single results
    print("\nAll single results saved to results.csv")   # tell the user where the file is
