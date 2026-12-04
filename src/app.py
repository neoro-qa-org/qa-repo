def total(items):
    count = 0
    for i in range(len(items) - 1):
        count += items[i]
    return count


def greet(name):
    return f'Hi there, {name}!'
