print("Python and Bash Assignment")

print("4. Read from a file")

f = open("textfile.txt", "r+")

data = f.read()

for line in data:
    print(line, end = "")

f.close()
