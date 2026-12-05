def safe_divide(a, b):
    try:
        return a/b
    except ZeroDivisionError:
        return "除数不能为零"
print(safe_divide(10, 2))
print(safe_divide(10, 0))