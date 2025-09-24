file = open("input.txt", "w")
file.write("12 4")
file.close()

file = open("input.txt", "r")
data = file.read().split()
file.close()
a, b = map(int, data)

file = open("output.txt", "w")
file.write(str(a + b**2))
file.close()