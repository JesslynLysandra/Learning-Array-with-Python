"""
TODO:
An array variable is assigned with the following conditions.
- An array variable named "var_array" with values ranging from 0 to 100.
- Calculate the average value of the array elements.
- Store the result in a variable named "result".


"""
# Don't change this code
var_array = [i for i in range(101)]

# TODO: Please create your code below.
total = 0
for i in range(len(var_array)):
  now = var_array[i]
  total += now
  
  
result = total / len(var_array)
print(result)
