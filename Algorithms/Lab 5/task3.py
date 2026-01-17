inputfile = open("task3.input.txt", "r")
lines = inputfile.readlines()

task_no = int(lines[0].strip())
task_list = [int(i) for i in lines[1].split()]
task_list.sort()
cl = lines[2].strip()

J = []
ts = []

x = 0
J_h = 0
j_h =0

for c in cl:
    if c == "J":
        ts.append(task_list[x])
        J.append(task_list[x])
        J_h += int(task_list[x])
        #print(J_h)
        x += 1
    elif c == "j":
        j = J.pop()
        ts.append(j)
        j_h += int(j)

with open("task3.output.txt", "w") as f:
    print(*ts, end = " ", file=f)
    print('\n'"Jack will work for", J_h, "hours", file=f)
    print("Jill will work for", j_h, "hours", file=f)