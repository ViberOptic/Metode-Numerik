import sys

def print_matrix(matrix, title="Matriks"):

    print(f"\n--- {title} ---")
    rows = len(matrix)
    for i in range(rows):
        row_content = "  ".join([f"{val:7.3f}" for val in matrix[i][:-1]])
        print(f"[ {row_content}  | {matrix[i][-1]:7.3f} ]")

def gauss_jordan(matrix):
    n = len(matrix)
    
    print("Memulai Perhitungan Metode Gauss-Jordan...")
    print_matrix(matrix, "Matriks Awal")

    for i in range(n):
        pivot_row = i
        for k in range(i + 1, n):
            if abs(matrix[k][i]) > abs(matrix[pivot_row][i]):
                pivot_row = k
        
        if pivot_row != i:
            matrix[i], matrix[pivot_row] = matrix[pivot_row], matrix[i]
            print(f"\n[Info] Menukar Baris {i+1} dengan Baris {pivot_row+1} untuk pivoting.")

        if abs(matrix[i][i]) < 1e-10:
            sys.exit("Error: Matriks Singular, tidak dapat diselesaikan dengan metode ini.")

        pivot = matrix[i][i]
        for j in range(i, n + 1):
            matrix[i][j] /= pivot
        
        print_matrix(matrix, f"Langkah {i+1}A: Normalisasi Baris {i+1} (Diagonal=1)")

        for k in range(n):
            if k != i:
                factor = matrix[k][i]
                for j in range(i, n + 1):
                    matrix[k][j] -= factor * matrix[i][j]
        
        print_matrix(matrix, f"Langkah {i+1}B: Eliminasi Kolom {i+1}")

    solution = [row[n] for row in matrix]
    return solution

if __name__ == "__main__":
    system_matrix = [
        [ 2.0, -1.0,  0.0,  5.0],
        [-1.0,  2.0, -1.0,  0.0],
        [ 0.0, -1.0,  2.0,  5.0]
    ]

    try:
        hasil = gauss_jordan(system_matrix)
        
        print("\n" + "="*30)
        print("   HASIL AKHIR (SOLUSI)")
        print("="*30)
        
        variabel = ['I1', 'I2', 'I3']
        for i, val in enumerate(hasil):
            print(f"   {variabel[i]} = {val:.3f} Ampere")
            
        print("="*30 + "\n")
        
        cek = 2*hasil[0] - 1*hasil[1] + 0*hasil[2]
        print(f"Validasi Persamaan 1 (2*I1 - I2): {cek:.3f} (Harusnya 5.000)")

    except Exception as e:
        print(f"Terjadi kesalahan: {e}")
