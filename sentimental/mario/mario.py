
number = 0
while not number in range(9) or number == 0:
    try:
        number = int(input("Hight:"))
    except:
        number = 0
for i in range(number):
    print((number - i - 1)*" "+(i + 1)*"#"+"  "+(i + 1)*"#")
