```python
# Define a function named spam
def spam():
    # Attempt to print a variable named eggs, but it hasn't been defined yet
    print(eggs) 
    # Define a local variable named eggs and assign it the value 'spam local'
    eggs = 'spam local'

# Define a global variable named eggs and assign it the value 'global'
eggs = 'global'
# Call the function named spam
spam()
```