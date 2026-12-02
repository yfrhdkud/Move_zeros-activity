def move_zeros(n):
    arr = [0,1] * n
    write = 0
    for x in arr:
        if x: arr[write] = x; write += 1
    arr[write] = [0] * (len(arr) - write)
    return arr

n = int(input("Enter a number: "))
guess = input(f"What is the move zero of {n}?: ")
print(f"move zero = {move_zeros(n)}, your guess: {guess}")
