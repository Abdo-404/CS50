letters = 0
words = 1
sentences = 0
i = 0
index = 0
L = 0
S = 0
name = str(input("Text: "))

for i in name:
    if (i != ' ' and i != '.' and i != '!' and i != '?' and
            i != '\n' and i != '\t'):
        letters += 1
    if (i == '.' or i == '!' or i == '?'):
        sentences += 1
    if (i == ' '):
        words += 1
        
L = float(letters / words * 100)
S = float(sentences / words * 100)
index = float(0.0588 * L - 0.296 * S - 15.8)

if (index < 1):
    print("Before Grade 1")
elif (index >= 16):
    print("Grade 16+")
else:
    print("Grade", int(index))
