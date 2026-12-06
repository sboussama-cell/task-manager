stack = []
stack.append("a")
stack.append("b")
stack.append("c")
print(stack.pop())
print(stack.pop())
print(stack)
queue = []
queue.append("ali")
queue.append("omar")
queue.append("sara")
print(queue.pop(0))
print(queue)
names = {"ali","omar","ali","sara","omar"}
print(names)
print(len(names))
print("ali" in names)
numbers = [4,8,15,16,23,42]
def linear_search(items, target):
    for i in range(len(items)):
     if items[i] == target:
        return i
    return -1
print(linear_search(numbers, 15))
print(linear_search(numbers, 99))
nums = [42,8,23,4,16,15]
print(sorted(nums))
nums.sort()
print(nums)
print(sorted(nums, reverse=True))
def bubble_sort(items):
   n = len(items)
   for i in range(n):
     for j in range(n - i - 1):
      if items[j]> items[j + 1]:
         items[j], items[j + 1] = items[j + 1], items[j]
   return items
print(bubble_sort([42,8,23,4,16,15]))
def binary_search(items, target):
  low = 0
  high = len(items) - 1
  while low <= high:
    mid = (low + high) // 2
    if items[mid] == target:
     return mid 
    elif items[mid] < target:
      low = mid + 1
    else:
      high = mid - 1 
  return -1
numbers = [4,8,15,16,23,42]
print(binary_search(numbers, 23))
print(binary_search(numbers, 99))




