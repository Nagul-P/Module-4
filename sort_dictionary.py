dictionary = {'banana': 'yellow', 'apple': 'red', 'cherry': 'maroon', 'date': 'brown'}

sorted_by_keys = dict(sorted(dictionary.items()))

sorted_by_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))

print("Original dictionary:", dictionary)
print("Sorted by keys:", sorted_by_keys)
print("Sorted by values:", sorted_by_values)
