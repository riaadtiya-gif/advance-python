def get_numbers():
    yield 1
    yield 2
    yield 3
gen = get_numbers()
print(next(gen))
print(next(gen))