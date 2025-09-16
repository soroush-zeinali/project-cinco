import sys
b = [' '] * 9
wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
p = 'X'
print("homes are 1 to 9 \n1 2 3\n4 5 6\n7 8 9\n")
for i in range(9):
    print(b[0],b[1],b[2])
    print(b[3],b[4],b[5])
    print(b[6],b[7],b[8])
    m = input("turn" + p + ": ")
    if m.isdigit() and 1 <= int(m) <= 9 and b[int(m)-1] == ' ':
        b[int(m)-1] = p
    for a,b1,c in wins:
        if b[a] == b[b1] == b[c] != ' ':
            print("winner:", p)
            sys.exit()
    p = 'O' if p == 'X' else 'X'
print("equal")