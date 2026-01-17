inputfile = open("task1.input.txt", "r")
lines = inputfile.readlines()
n =int(lines[0].strip())

#print(n)
assign = []

for i in range(1, n+1):
    st, et = (int(j) for j in lines[i].split())
    assign.append((et, st))
    assign.sort()

#print(assign)

task=0
end=0
task_done=[]

for i in range(len(assign)):
    if ((assign[i][1]) >= end) and ((assign[i][0]) >= end):
        task_done.append(assign[i])
        end = (assign[i][0])
        task+=1
    else:
        continue

#print(task_done)

with open("task1.output.txt", "w") as f:
    print(task, file=f)
    for j in range(len(task_done)):
        print(task_done[j][1], task_done[j][0], file=f)
