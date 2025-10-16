def multiply_n_iterations(n, m):
    result = 0
    for _ in range(n):
        result += m
    return result

def multiply_1_iteration(n, m):
    return n * m

n = int(input("Enter first number: "))
m = int(input("Enter second number: "))

print("Using n iterations:", multiply_n_iterations(n, m))
print("Using 1 iteration:", multiply_1_iteration(n, m))
