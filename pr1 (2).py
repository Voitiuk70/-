print("Hello, World!")

var_int = 42
var_float = 3.14
var_complex = 2 + 3j
var_str = "Python 3"
var_bool = True
var_none = None
var_list = [10, 20, 30]
var_tuple = ("a", "b")
var_set = {1, 2, 3}
var_dict = {"name": "Anton", "variant": 5}

items = [var_int, var_float, var_complex, var_str, var_bool, var_none, var_list, var_tuple, var_set, var_dict]
for val in items:
    print(val, "->", type(val))

a = 15
b = 4
print(a + b, a - b, a * b, a / b, a // b, a % b, a ** b)
print(a == b, a != b, a > b, a < b, a >= b, a <= b)
print(True and False, True or False, not False)