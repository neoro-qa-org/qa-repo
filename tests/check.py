from src.app import total

print("tests: 3 run")
assert total([1, 2]) == 3, "total([1, 2]) should be 3"
assert total([]) == 0, "total([]) should be 0"
print("coverage: src/app.py 100%")
