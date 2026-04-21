# ========== how python handle memory management ==================
# 1. Python manages memory automatically using "reference counting" and a "garbage collector".

# 2. Each object has a reference count — when reference count zero, the memory is released.
# 3. Python also has a garbage collector to handle circular references that can't be cleaned up by reference counting alone.

# 4. When an object is about to be destroyed, Python calls its destructor method  __del__(self)  if it's defined.
# This allows us to clean up resources
# like files or database connections before the object is deleted.

# # 1. Reference counting : eg1
# x = [1, 2, 3]  # ref count = 1
# y = x          # ref count = 2
# del x          # ref count = 1
# del y          # ref count = 0 → Python deletes the list because after deleting these variable no longer needed.
#
# # eg2 :
# import sys
# x = [1, 2, 3] #increse referece count
# b = x   #increse referece count
# y = [x]
#
# class MyClass:
#     pass
# obj = MyClass()
# obj.attr = x    #increse referece count
#
# print(sys.getrefcount(x))  #increse referece count count = 5
#
# # for simple function not incresing reference count outside the function but
# # inside fuction increase the count this because of after execution complete function delete unused objs.
# def my_func(obj):
#     print("Inside function:", sys.getrefcount(obj))  # Higher count
#     return obj
#
# print(my_func(x))
# =============================================================================

# 2. Circular Reference (Simple Words):
# 1. Sometimes two or more objects point to each other same reference.
#
# 2.So even if you delete the variables, their reference count never becomes 0,
# because they are still pointing to each other.This is called a circular reference.
#
# 3. Python’s garbage collector is smart — it checks for these loops and cleans them up.
#
# class Node():
#     def __init__(self):
#         self.ref = None
# a = Node()
# b = Node()
#
# a.ref = b
# b.ref = a
#
# del a
# del b
#
# # still in memory unless garbage collector removes it.
# ===================================================================================
# how python know these are unused object now it times to delete it?
# ans : if the reference count goes to 0 then python understand there is no referece
# of this obj then it will go for delete.