N = 7 
matrix = [[0]*N for _ in range(N)] 
for i in range(N):
    for j in range(N):
        if i == 0 or i == N-1 or j == 0 or j == N-1:
            matrix[i][j] = 4
        elif i == 1 or i == N-2 or j == 1 or j == N-2:
            matrix[i][j] = 5
        elif i == 2 or i == N-3 or j == 2 or j == N-3:
            matrix[i][j] = 6
        else:
            matrix[i][j] = 7 
print("Двовимірний масив 7x7 (Варіант 18):")
for row in matrix:
    for value in row:
        print(value, end=" ")
    print()
