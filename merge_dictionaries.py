dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}

def merge(d1, d2):
    merged = {**d1, **d2}
    return merged

result = merge(dict1, dict2)
print("Merged dictionary:", result)
