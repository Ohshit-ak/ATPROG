import os
import numpy as np

def read_xyz(filename):
    """Read a .xyz file and return the atomic symbols and coordinates."""
    with open(filename, 'r') as f:
        lines = f.readlines()
    num_A = int(lines[0].strip())
    A_elements = lines[1].strip().split()
    num_B = int(lines[2].strip())
    B_elements = lines[3].strip().split()
    
    return A_elements, B_elements, num_A, num_B, lines[4:]

def construct_matrices(lines, mat_A, mat_B, len_A, len_B):
    """Construct matrices from lines of file."""
    for i in range(len_A):
        line = lines[i].strip().split()
        for j in range(len_A):
            mat_A[i][j] = float(line[j])

    for i in range(len_A):
        line = lines[i + len_A].strip().split()
        for j in range(len_B):
            mat_B[i][j] = float(line[j])
    
    return mat_A, mat_B

def comp(mat):
    """Normalize matrix rows."""
    for i in range(len(mat)):
        row_sum = np.sum(mat[i])
        if row_sum != 0:
            mat[i] = mat[i] / row_sum
    return matos
import numpy as np

def read_xyz(filename):
    """Read a .xyz file and return the atomic symbols and coordinates."""
    with open(filename, 'r') as f:
        lines = f.readlines()
    num_A = int(lines[0].strip())
    A_elements = lines[1].strip().split()
    num_B = int(lines[2].strip())
    B_elements = lines[3].strip().split()
    
    return A_elements, B_elements, num_A, num_B, lines[4:]

def construct_matrices(lines, mat_A, mat_B, len_A, len_B):
    """Construct matrices from lines of file."""
    for i in range(len_A):
        line = lines[i].strip().split()
        for j in range(len_A):
            mat_A[i][j] = float(line[j])

    for i in range(len_A):
        line = lines[i + len_A].strip().split()
        for j in range(len_B):
            mat_B[i][j] = float(line[j])
    
    return mat_A, mat_B

def comp(mat):
    """Normalize matrix rows."""
    for i in range(len(mat)):
        row_sum = np.sum(mat[i])
        if row_sum != 0:
            mat[i] = mat[i] / row_sum
    return matos
import numpy as np

def read_xyz(filename):
    """Read a .xyz file and return the atomic symbols and coordinates."""
    with open(filename, 'r') as f:
        lines = f.readlines()
    num_A = int(lines[0].strip())
    A_elements = lines[1].strip().split()
    num_B = int(lines[2].strip())
    B_elements = lines[3].strip().split()
    
    return A_elements, B_elements, num_A, num_B, lines[4:]

def construct_matrices(lines, mat_A, mat_B, len_A, len_B):
    """Construct matrices from lines of file."""
    for i in range(len_A):
        line = lines[i].strip().split()
        for j in range(len_A):
            mat_A[i][j] = float(line[j])

    for i in range(len_A):
        line = lines[i + len_A].strip().split()
        for j in range(len_B):
            mat_B[i][j] = float(line[j])
    
    return mat_A, mat_B

def comp(mat):
    """Normalize matrix rows."""
    for i in range(len(mat)):
        row_sum = np.sum(mat[i])
        if row_sum != 0:
            mat[i] = mat[i] / row_sum
    return matos
import numpy as np

def read_xyz(filename):
    """Read a .xyz file and return the atomic symbols and coordinates."""
    with open(filename, 'r') as f:
        lines = f.readlines()
    num_atoms = int(lines[0].strip())
    print(f"Number of atoms: {num_atoms}")
    A_elements = set()
    B_elements = set()
    for i in range(1, num_atoms, 2):
        line = lines[i].strip().split()
        for j in range(len(line)):
            line[j] = int(line[j])
            A_elements.add(line[j])
    for i in range(2, num_atoms, 2):
        line = lines[i].strip().split()
        for j in range(len(line)):
            line[j] = int(line[j])
            B_elements.add(line[j])
    print(f"A elements: {A_elements}")
    print(f"B elements: {B_elements}")
    return A_elements, B_elements, len(A_elements), len(B_elements), lines


def construct_matrices(lines, matrix_A, matrix_B, len_A, len_B):
    num_runs = int(lines[0].strip())
    for i in range(1, num_runs, 2):
        line = lines[i].strip().split()
        for j in range(len(line)):
            line[j] = int(line[j])
        for k in range(len(line) - 1):
            m = line[k]
            n = line[k + 1]
            matrix_A[m][n] += 1.00

    for i in range(1, num_runs, 2):
        linep = lines[i].strip().split()
        line = lines[i + 1].strip().split()
        for j in range(len(line)):
            line[j] = int(line[j])
            linep[j] = int(linep[j])
        for k in range(len(line)):
            m = linep[k]
            n = line[k]
            matrix_B[m][n] += 1.00
    return matrix_A, matrix_B


def comp(matrix):
    for i in range(len(matrix)):
        sum_row = np.sum(matrix[i])
        if sum_row > 0:
            matrix[i] = matrix[i] / sum_row
    return matrix

def append_matrix_to_file(matrix, filename):
    with open(filename, 'a') as f:
        np.savetxt(f, matrix, fmt='%.6f')
    print(f"Matrix appended to {filename}")

def main():
    a = int(input("select file 1 or 2: "))
    if a == 1:
        input_file = "dataset1.in"
        
    elif a == 2:
        input_file = "dataset2.in"
    else:
        print("Invalid selection.")
        return

    A_elements, B_elements, len_A, len_B, lines = read_xyz(input_file)
    matrix_A = np.zeros((len_A, len_A), dtype=float)
    matrix_B = np.zeros((len_A, len_B), dtype=float)

    matrix_A, matrix_B = construct_matrices(lines, matrix_A, matrix_B, len_A, len_B)
    matrix_A = comp(matrix_A)
    matrix_B = comp(matrix_B)

    print("Probability Matrix A:")
    print(matrix_A)
    print("Probability Matrix B:")

    print(matrix_B)
    output_file = "sol-1-1.txt"
    append_matrix_to_file(matrix_A, output_file)
    append_matrix_to_file(matrix_B, output_file)

if __name__ == "__main__":
    main()
