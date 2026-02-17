# import requests
# import mysql.connector
# import pandas as pd

def draw_pyramid(n: int) -> None:
    grid = [[" " for j in range((n * 2) - 1)] for i in range(n)]
    
    for i in range(n):
        middle = int(((n * 2) - 1) / 2)
        grid[i][middle] = "*"
        left = middle - 1
        right = middle + 1
        for j in range(i):
            grid[i][left] = "*"
            grid[i][right] = "*"
            
            left -= 1
            right += 1
    
    for i in range(n):
        # for j in range((n * 2) - 1):
        #     print("", grid[i][j])
        print("".join(grid[i]))

n = 10
draw_pyramid(n)

