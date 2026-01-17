inputfile = open("task2.input.txt", "r")
lines = inputfile.readlines()

X,Y,Z = lines[0].strip(), lines[1].strip(), lines[2].strip()

def lcs(X,Y,Z):

    m, n, o = len(X), len(Y), len(Z)

    p = [[[0 for p in range(o+1)] for q in range(n+1)] for r in range(m+1)]
    for i in range(1,m+1):
        for j in range(1,n+1):
            for k in range(1,o+1):
                p[i][j][k] = max([p[i-1][j][k],p[i][j-1][k],p[i][j][k-1]]);

                if X[i-1] == Y[j-1] and Y[j-1] == Z[k-1]:
                    p[i][j][k] = max(p[i][j][k],p[i-1][j-1][k-1] + 1)

    return p[m][n][o]

match_len = lcs(X,Y,Z)

#print(match_len)

with open("task2.output.txt", "w") as f:
    print(match_len, file=f)
