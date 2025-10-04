print("Введіть координати першої клітинки:")
x1 = int(input("x1="))
y1 = int(input("y1="))
print("Введіть координати другої клітинки:")
x2 = int(input("x2="))
y2 = int(input("y2="))
if abs(x1-x2) == abs(y1-y2):
    print("Yes")
else:
    print("No")
          