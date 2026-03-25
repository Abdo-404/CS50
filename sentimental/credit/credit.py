c = 0
sam = 0
number = 0
numberArray = {}
while number < 100000000 or number > 9999999999999999:
    try:
        number = int(input("Number: "))
    except:
        number = 0
while number != 0:
    numberArray[c] = number % 10
    if c % 2 == 0:
        sam += numberArray[c]
    else:
        odd = 2 * numberArray[c]
        while odd != 0:
            sam += odd % 10
            odd = int(odd / 10)
    number = int(number / 10)
    c += 1

if sam % 10 == 0:
    visa = (numberArray[c - 1] * 10) + numberArray[c - 2]
    if (visa == 34 or visa == 37) and c == 15:
        print("AMEX")
    elif visa > 50 and visa < 56 and c == 16:
        print("MASTERCARD")
    elif numberArray[c - 1] == 4 and (c == 16 or c == 13):
        print("VISA")
    else:
        print("INVALID")
else:
    print("INVALID")
