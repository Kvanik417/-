import time
def calc_fib(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


file = open("input.txt", "w")
file.write("10")
file.close()


file = open("input.txt", "r")
n = int(file.read().strip())
file.close()

start_time = time.perf_counter()
result = calc_fib(n)
end_time = time.perf_counter()

result = calc_fib(n)

file = open("output.txt", "w")
file.write(str(result))
file.close()

print("Время выполнения:", end_time - start_time, "секунд")