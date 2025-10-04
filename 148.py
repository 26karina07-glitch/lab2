numbers = input("Введіть число: ")
#Get the last digit
last_digit = int(numbers[-1])
if last_digit % 2 == 0:
    print(True)    
else:
    print(False)

    