def fibonachi(N):
    fib = []
    i = 0
    if N >= 0:
        fib.append(0)
        i += 1
    if N >= 1:
        fib.append(1)
        i += 1
    while fib [i] < N:
        fib.append(fib[i - 1] + fib [i - 2])
        i += 1
    return fib, i
    

N = 15
fibonachi(N)
print(fibonachi(N))
