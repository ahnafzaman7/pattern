n = int(input("enter number of rows: "))
mid = (n + 1) // 2
for i in  range (1, mid + 1):
    print(" " * (mid +1), end="")
print(" ".join(str(x) for x in range(1,2*i)))

for i in range (mid -1,0,-1):
    print(" " * (mid +1), end="")
    print(" ".join(str(x) for x in range(1,2*i)))
