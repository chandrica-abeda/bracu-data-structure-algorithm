inputfile = open("task2.input.txt", "r")
lines = inputfile.readlines()
n, m = (int(j) for j in lines[0].split())

#print(n)
assign = []

for i in range(1, n+1):
    st, et = (int(j) for j in lines[i].split())
    assign.append((et, st))
    assign.sort()

#print(assign)

task=0
end=0
j = 0
task_done=[]

while m>0 :
    for i in range(len(assign)):
        if ((assign[j][1]) >= end) and ((assign[j][0]) >= end):
            task_done.append(assign[j])
            end = (assign[j][0])
            assign.pop(j)
            #print(assign)
            task+=1
        else:
            j+=1
            continue
    m-=1
    j = 0
    end =0
    #print(assign)

#print(task)
#print(task_done)

with open("task2.output.txt", "w") as f:
    print(task, file=f)


