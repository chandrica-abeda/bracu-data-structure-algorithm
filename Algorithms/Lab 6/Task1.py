inputfile = open("task1.input.txt", "r")
lines = inputfile.readlines()

n =int(lines[0].strip())
match_seq=(lines[1].strip())
predicted_seq=(lines[2].strip())

def lcs(X,Y):
    m, n = len(X), len(Y)

    p=[[0 for p in range (n+1)]for q in range(m+1)]
    for i in range(m + 1):
        for j in range(n + 1):
            if i==0 or j==0:
                p[i][j]=0
            elif X[i-1]==Y[j-1]:
                p[i][j] = p[i-1][j-1]+1
            else:
                p[i][j] = max(p[i-1][j], p[i][j-1])
    matching = ""

    i = m
    j = n
    while i > 0 and j > 0:
        if X[i-1] == Y[j-1]:
            matching = X[i-1] + matching
            i-= 1
            j-=1
        elif p[i-1][j] > p[i][j-1]:
            i-=1
        else:
            j-=1

    return matching

dict = {"Y": "Yasnaya",
        "R": "Rozhok",
        "S": "School",
        "P": "Pochinki",
        "F": "Farm",
        "M": "Mylta",
        "H": "Shelter",
        "I": "Prison"
        }

matching = lcs(predicted_seq,match_seq)
c=(len(matching)/n)*100

#print(matching)
#print(c)

with open("task1.output.txt", "w") as f:
    for x in matching:
        print(dict[x], end=" ", file=f)
    print("\nCorrectness of prediction: ", c, "%",file=f)


