import construct as ct
import numpy as np
import os

def trim(A):
    """Remove first row and first column of transition matrix."""
    A_trimmed = A[1:, 1:]
    return A_trimmed

def trim1(B):
    """Remove first row of emission matrix."""
    B_trimmed = B[1:, :]
    return B_trimmed

def get_pi(A):
    """Extract initial probabilities from first row of transition matrix."""
    pi = [0] * (len(A) - 1)
    for i in range(1, len(A)):
        pi[i - 1] = A[0][i]
    return pi

def viterbi(obs, A, B, pi):
    """
    obs: list of observations (integers)
    A: transition matrix (NxN)
    B: emission matrix (NxM)
    pi: initial probability distribution (length N)
    """
    N = A.shape[0]   # number of states
    T = len(obs)     # number of observations

    dp = np.zeros((T, N))
    back = np.zeros((T, N), dtype=int)

    # Initialization
    for s in range(N):
        dp[0][s] = pi[s] * B[s][obs[0]]
        back[0][s] = 0

    # Recursion
    for t in range(1, T):
        for s in range(N):
            probs = dp[t-1] * A[:, s] * B[s][obs[t]]
            back[t][s] = np.argmax(dp[t-1] * A[:, s])
            dp[t][s] = np.max(probs)

    # Termination
    best_last_state = np.argmax(dp[T-1])

    # Backtrack
    best_path = [best_last_state]
    for t in range(T - 1, 0, -1):
        best_path.insert(0, back[t][best_path[0]])

    return best_path, dp

def get_data(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    
        ds = int(lines[0].strip().split()[0])   
        if ds == 1:
            A_elements, B_elements, len_A, len_B, lines1 = ct.read_xyz("dataset1.in")
            mat_A = np.zeros((len_A, len_A), dtype=float)
            mat_B = np.zeros((len_A, len_B), dtype=float)
            mat_A, mat_B = ct.construct_matrices(lines1, mat_A, mat_B, len_A, len_B)
        elif ds == 2:
            A_elements, B_elements, len_A, len_B, lines1 = ct.read_xyz("dataset2.in")
            mat_A = np.zeros((len_A, len_A), dtype=float)
            mat_B = np.zeros((len_A, len_B), dtype=float)
            mat_A, mat_B = ct.construct_matrices(lines, mat_A, mat_B, len_A, len_B)
        else:
            raise ValueError("Dataset selection must be 1 or 2")

        # Normalize
        mat_A = ct.comp(mat_A)
        mat_B = ct.comp(mat_B)

        # Get pi and trim
        pi = get_pi(mat_A)
        mat_A = trim(mat_A)
        mat_B = trim1(mat_B)

        return lines[1:], mat_A, mat_B, pi, list(A_elements), list(B_elements)

def get_test():
    lines, A, B, pi, A_elements, B_elements = get_data("input.txt")
    print(lines)
    t = int(lines[0].strip())  # number of test cases
    results = []

    line_idx = 1
    for _ in range(t):
        num_obs = int(lines[line_idx].strip().split()[0])
        line_idx += 1
        obs = list(map(int, lines[line_idx].strip().split()))
        line_idx += 1

        path, dp = viterbi(obs, A, B, pi)
        results.append(" ".join(str(state + 1) for state in path))  # shift state index +1 for human-readable

    # Save to output file
    with open("sol-2.txt", "w") as f:
        for r in results:
            f.write(r + "\n")

    print("Results written to sol-2.txt")

def main():
    get_test()

if __name__ == "__main__":
    main()
