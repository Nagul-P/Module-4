# 🔤 Dictionary-Python Program to Sort a Dictionary by Keys and Values

This Python program demonstrates how to sort a dictionary:
- Alphabetically by keys
- Alphabetically by values

---

## 🎯 Aim

To write a Python program that sorts a dictionary's:
- Keys in alphabetical order
- Values in alphabetical order

---

## 🧠 Algorithm

1. **Start the program.**
2. **Define** a dictionary with key-value pairs.
3. **Sort by Keys**:
   - Use `sorted(dictionary.items())`
   - Convert the result to a dictionary using `dict()`
4. **Sort by Values**:
   - Use `sorted(dictionary.items(), key=lambda item: item[1])`
   - Convert the result to a dictionary using `dict()`
5. **Display** the original and sorted dictionaries.
6. **End the program.**

---

## 🧪Program

```python
dictionary = {'banana': 'yellow', 'apple': 'red', 'cherry': 'maroon', 'date': 'brown'}

sorted_by_keys = dict(sorted(dictionary.items()))

sorted_by_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))

print("Original dictionary:", dictionary)
print("Sorted by keys:", sorted_by_keys)
print("Sorted by values:", sorted_by_values)
```

## Sample Output

```text
Original dictionary: {'banana': 'yellow', 'apple': 'red', 'cherry': 'maroon', 'date': 'brown'}
Sorted by keys: {'apple': 'red', 'banana': 'yellow', 'cherry': 'maroon', 'date': 'brown'}
Sorted by values: {'date': 'brown', 'cherry': 'maroon', 'apple': 'red', 'banana': 'yellow'}
```

## Result

The program was executed successfully and sorted the dictionary alphabetically by both keys and values.

