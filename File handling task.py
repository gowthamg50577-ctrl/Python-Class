#1

f=open("text.txt","r")
print("Lines",len(f.readlines()))
f.seek(0)
print("Words",len(f.read().split()))
f.close()

#2
with open("text.txt","w") as f:
    d=input("Enter the content ")
    f.write(d)

#3
with open("text.txt","a") as f:
    d=input("Enter the content ")
    f.write(d)

#4
with open("text.txt","r") as f:
    d=f.read()
with open("text2.txt","w") as f:
    f.write(d)

#5
with open("text.txt","r") as f:
    d=f.read().split()
    for i in range(1,len(d)):
        print(f"{i}. {d[i-1]}")

#6
n = input("Enter the word: ")
with open("text.txt", "r") as f, open("text2.txt", "w") as f1:
    for line in f:
        if n in line:
            f1.write(line)
             
#7
with open("text.txt", "r") as f, open("text2.txt", "w") as f1:
    d=f.read()
    d=d.swapcase()
    f1.write(d)

#8
with open("text.txt", "r") as f, open("text2.txt", "r") as f1,open("text3.txt", "w") as f2:
    d=f.read()
    h=f1.read()
    f2.write(d+h)

#9
with open("text.txt", "r") as f, open("text2.txt", "w") as f1:
    for line in f:
        if line!="\n":
            f1.write(line)

#10
with open("text.txt", "w") as f:
    f.write("Name, Score\n")
n = int(input())
for _ in range(n):
    record = input()
    with open("text.txt", "a") as f:
        f.write(record + "\n")
