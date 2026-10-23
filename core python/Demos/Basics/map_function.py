def sq(n):
    return n*n

data = [1,2,3,4,5]

# method 1
# result = list(map(sq,data))

# method 2
result = list(map(lambda n:n*n,data))
print(result)