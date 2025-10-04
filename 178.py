times = int(input("Введіть t:"))
t = times % 10
if t < 3:
    print("green")
elif t % 10 < 5:
    print("red")
else:
    print("green")
