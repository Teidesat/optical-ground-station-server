def testing_generator():
    for i in range(10):
        yield i

x = list(testing_generator())
print(x)