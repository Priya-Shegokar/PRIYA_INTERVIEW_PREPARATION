# import dataclasses

# 1. ============= Print prime numbers upto 10 =>
# Prime number : a number which is greater than 1 and only divided by 1 or itself ========
# for num in range(10):
#     if num>1:
#         for i in range(2,num):
#             if num%i == 0:
#                 break
#         else:
#             print(num, end=" ")

# 2. ================ fibonacci series =====================
# first,second = 0,1
# for i in range(10):
#     print(first)
#     first,second = second, first+second

# ========== fibonacci series : using recursive function ===========
# def fibonacci(num):
#     if num<=1:
#         return num
#     else:
#         return fibonacci(num-1) + fibonacci(num-2)
#
# for i in range(10):
#     print(fibonacci(i))

# 3. =============== find factorial of any number using recursive function =========
#
# def fact(num):
#     if num==0:
#         return 1
#     else:
#         return num*fact(num-1)
#
# print(fact(5))

# ============ find factorial using for loop ==================

# num = int(input('enter number: '))
# result = 1
# for i in range(1,num+1):
#     result = result*i
#
# print(result)

# 4. ========= perfect number : A number which is equal to sum of its positive diviser ==========

# num = int(input("enter number : "))
# result = 0
# for i in range(1,num):
#     if num%i == 0:
#        result+=i
#
# if num == result:
#     print("perfect number: ",result)
# else:
#     print('not a perfect number')

# === using for loop ====

# for num in range(1,500):
#     result = 0
#     for i in range(1,num):
#         if num%i == 0:
#             result+=i
#     if result == num:
#         print('perfect num:',num)

# # ======= Armstrong number = sum of nth power of its digit ====
# for num in range(500):
#     power = len(str(num))
#     new_num = num           # original num getting modified
#     result = 0
#     while num>0:
#         digit = num%10                   # will get single digit
#         result = result+digit**power
#         num = num//10                    # will get Remaining digits.  It is reminder
#     if new_num == result:
#         print("Armstrong number : ",new_num)

# # ========== sum of its digit =======
# num = int(input("enter a number :"))
# result = 0
# while num>0:
#     digit = num%10
#     result = result+digit
#     num = num//10
# print('result ===>',result)

# # ====== substring of string ======
# mystr = "abcd"
# for i in range(len(mystr)):
#     for j in range(i+1,len(mystr)+1):
#         print(mystr[i:j], end=" ")
#     print()

# ====== year is leap year or not ====
# year = int(input('enter a year : '))
# if year%4 == 0:
#     if year%100 == 0:
#         if year%400 == 0:
#             print('It is century leap year') # 1200
#         else:
#             print('not century leap year') # 1100,1700
#     else:
#         print('leap year') #2004
# else:
#     print('not a leap year') #2005
# ======== or optimise code ====
# if (year%4 == 0 and year%100 !=0) or year %400==0:
#     print("leap year")
# else:
#     print('not leap year')

# ======== reverse string ======
# mystr = "priya"
# print(mystr[::-1])
#  ====== or using for loop ====
# mystr = "priya"
# result = ""
# for i in mystr:
#     result = i+result
#     print(result)
# print(result)

# ======= check the string palindrom or not =======
# palindrom = reading from left to right or right to left it should be same =====

# mystr = input('enter a string : ')
# reverse_str = mystr[::-1]
# if mystr == reverse_str:
#     print('It is palindrom.')
# else:
#     print('It is not palindrom.')

# # ========= find longest palindrom substring in a string ===
# mystr = "babad"
# output = []
# for i in range(len(mystr)):
#     for j in range(i+1,len(mystr)+1):
#         if mystr[i:j] == mystr[i:j][::-1]:
#              output.append(mystr[i:j])
#
# new_output = sorted(output,key=len)
# print(new_output[-2])

# # ====== python code to check string if it palidrom then divide a string into two and then concat string ====
# mystr = "madam"
# if mystr == mystr[::-1]:
#     print('yes it palindrom :')
#     mid = len(mystr)//2
#     first_half = mystr[:mid]
#     second_half = mystr[mid:]
#     concat_str = first_half+second_half
#     print('concat string : ',concat_str)
# else:
#     print('not palindrom')

# ====== anagram = both string having same lentgh and same char but order can be different =====
# input1 = "listen"
# input2 = "silent"
# if sorted(input1) == sorted(input2):
#     print("It is anagram.")
# else:
#     print('It is not anagram.')

# ========= anagram without sorting ==============================
# str1 = 'listen'
# str2 = 'silent'

# dict1 = {i.lower():str1.count(i) for i in str1}
# dict2 = {i.lower():str2.count(i) for i in str2}

# if dict1 == dict2:
#     print('Anagram')
# else:
#     print('not Anagram')

# # ====== reverse vowels from a string ======
# mystr = "hEllo"
# vowels = "aeiou"
# exsting_vowels = [i for i in mystr if i.lower() in vowels]
# new_str = ""
# for i in mystr:
#     if i.lower() in vowels:
#         new_str = new_str + exsting_vowels.pop()
#     else:
#         new_str = new_str +i
#
# print(new_str)


# # ===== need to check string is balanced or not =========
# s = "{[()]}"
# # s = "{[(])}"
# # s = "{]"
# bracket_map = {'{':'}','[':']','(':')'}
# openings = []
# def myfun(mystr):
#     for i in mystr:
#         if i in bracket_map:
#             openings.append(i)
#         elif i in bracket_map.values():
#             if not openings or bracket_map[openings.pop()]!=i:
#                 return "not balanced"
#
#     return "balanced"
# print(myfun(s))

# # ================ list of all  subarray having length = target ==============
# mystr = "priya"
# target = 4
# mylist = []
# for i in range(len(mystr)):
#     for j in range(i + 1, len(mystr) + 1):
#         if len(mystr[i:j]) == target and mystr[i:j] not in mylist:
#             mylist.append(mystr[i:j])
#         print(mystr[i:j], end=" ")
#     print()
#
# print("mylist ==>", mylist)

# ========= correct the spelling of str2 as str1 ========
# str1 = "apple"
# str2 = "alepp"
# str_map = {char : idx for idx,char in enumerate(str1)}
# new = sorted(str1,key= lambda x:str_map[x])
# new_str = "".join(new)
# print(new_str)

# # ====== find how many char in str ====
# mystr = "priyyyaaaaa"
# new_dict = {i:mystr.count(i) for i in mystr}
# print(new_dict)

# # ====== swap variable ======
# a,b = 4,5
# a,b = b,a
# print(a,b)

# # ======= sort a string in a asending order ======
# mystr = "priya"
# a = list(mystr)
#
# for i in range(len(a)-1):
#     for j in range(len(a)-1):
#         if a[j]>a[j+1]:
#             a[j], a[j + 1] = a[j + 1], a[j]
#
# new_str = "".join(a)
# print(new_str)

# # ======== addition of "1,234,567,890" and "1,234,567,100" and result also comma separted ====

# a = "1,234,567,890"
# b = "1,234,567,100"
#
# a = a.replace(",","")
# b = a.replace(",","")
# c = int(a)+int(b)
# print(f"{c:,}")

# ======= pattern right angle triange ========
# num = int(input('enter a number : '))
# for i in range(num):
#     for j in range(i+1,num+1):
#         print("*", end= " ")
#     print()

# # ========= reverse pattern right angle triangle ====
# num = int(input('enter a number : '))
# for i in range(num,0,-1):
#     for j in range(i,0,-1):
#         print('*',end=" ")
#     print()


# ============================== list interview question ========================

# # ===== sort list without inbuilt method =====
# a = [3,2,5,1]
# for i in range(len(a)-1):
#     for j in range(len(a)-1):
#         if a[j]>a[j+1]:
#             a[j], a[j+1] = a[j+1], a[j]
# print(a)


# # ======= make unique list ======
# a = [3,5,6,2,3,4]
# unique_a = []
# for i in a:
#     if i not in unique_a:
#         unique_a.append(i)
# print(unique_a)

# # ======= find duplicate and its count from list ===
# a = [3,5,6,2,3,4,5,5]
# new_dict = {}
# for i in a:
#     if a.count(i)>1:
#         new_dict[i] = a.count(i)
# print(new_dict)

# # ======= addition of item of a list without inbuilt ====
# a = [1,2,4,5] #12
# result = 0
# for i in a:
#     result = result+i
# print(result)

# # ====== addition two element of two list and find secord largest num ====
# a = [1,2,3,4,5]
# b = [1,2,3,4,5]
# # new_list = []
# for i,j in zip(a,b):
#   new_list.append(i+j)
# second_largest = sorted(new_list)[-2]
# # print(new_list)
# print(second_largest)


# # ======== find missing numbers from this list ====
# a = [1,2,3,5]
# output = 4
# count = 0
# for i in range(1,len(a)+1):
#     count+=1
#     if count not in a:
#         print("missing number: ",count)

# # ===== find max number (persistant client) ======
# a = [2,3,1,99]
# max_num = a[0]
# for i in range(len(a)-1):
#     if a[i+1]>max_num:
#         max_num = a[i+1]
#
# print(max_num)      #99


# input = ['eat','tea','tan','ate','nat','bat']
# # output = [['eat','tea','ate'],['tan','nat'],['bat']]
# new_output = []
#
# for i in input:
#     sublist = []
#     for j in input:
#         if sorted(i) == sorted(j):
#             sublist.append(j)
#     if sublist not in new_output:
#         new_output.append(sublist)
# print('new output ====>',new_output)


# # ======= reverse list then grouping into 3 element in a list=====
# a = [3,2,6,5,1,8,4]
# # output = [[4,8,1],[5,6,2],[3]]
# b = a[::-1].copy()
# c = [b[i:i+3] for i in range(0,len(b),3)]
# print(c)

# ======================================== sum ===================================

# ======== Sum of each element of two list without any loop =====
# list1 = [1,2,3]
# list2 = [4,5,6]
# output = [5,7,9]
# new_list = list(map(lambda x,y : x+y,list1,list2 ))
# print(new_list)

# # ============== To find min length of subarray having sum of target value ===================
# a = [2,3,1,2,4,3]
# target = 7
# new_list = []
# for i in range(len(a)):
#     for j in range(i+1,len(a)+1):
#         if sum(a[i:j])==7 and a[i:j] not in new_list:
#             new_list.append(len(a[i:j]))
#         # print(a[i:j],end=" ")
#     # print()
# print(sorted(new_list)[0])

# ======= sum of pair list should be equal to the given sum  without nested for loop =======
# =========== recommened ======================
# mylist = [1, 2, 3, 4, 5, 6]
# sum_n = 7
# output = [[3, 4], [2, 5], [1, 6]]
# seen = set()
# myoutput = []
#
# for num in mylist:
#     seen.add(num)
#     complement = sum_n - num
#     if complement in seen:     # This will result into unique pair but if they allow duplicate then just change # if num in seen:
#         myoutput.append([complement, num])
# print(myoutput)

# =========== Not recommened ======================
# mylist = [1,2,3,4,5,6]
# sum_n = 7
# output = [[1,5],[3,4],[1,6]]
# myoutput = []
# for i in range(len(mylist)):
#     for j in range(len(mylist)):
#         sorted_list = sorted([mylist[i],mylist[j]])
#         if (mylist[i]+mylist[j] == sum_n) and sorted_list not in myoutput:
#             myoutput.append(sorted_list)
# print(myoutput)

# # === find the maximum sum of subarry using slide window  =======================
# a = [2, 1, 5, 1, 3, 2]
# k = 3
#
# window_sum = sum(a[:k])
# max_sum = window_sum
# for i in range(k,len(a)):
#     window_sum+=a[i]-a[i-k]  # slide the window nums[i] = add new element , nums[i-k]= eliminate old element.
#     max_sum = max(window_sum,max_sum)
# print(max_sum)

# ========= find the highest sum of sublist of list whose length is k and sublist should be unique ======
# input = [1, 5, 4, 2, 9, 9, 9]
# k = 3
# def is_unique_list(mylist):
#     if len(mylist) == len(set(mylist)):
#         return True
#     else:
#         return False
#
# mydict = {}
# for i in range(len(input)):
#     for j in range(i + 1, len(input) + 1):
#         if len(input[i:j]) == k:
#             if is_unique_list(input[i:j]):
#                 mydict[sum(input[i:j])] = input[i:j]
#
# new = sorted(mydict, reverse=True)
# print(new[0])

# ============= sum of sublist = 6 ====================
# a = [1, 2, 3, 4, 2]
# num = 6
# # output = [[1,2,3],[4,2]]
# mylist = []
# for i in range(len(a) + 1):
#     for j in range(i + 1, len(a) + 1):
#         print(a[i:j])
#         if sum(a[i:j]) == num:
#             mylist.append(a[i:j])
#
# print(mylist)

# ====================================================================
# ==================== Easebuzz ========================================
# # find peak element eg : output = [9,10]
# a = [1, 9, 7, 8, 10]
# n = len(a)
# output = []
# for i in range(n):
#     if ((i == 0 and a[i] > a[i + 1]) or
#             (i == n - 1 and a[i] > a[i - 1]) or
#             (0 < i < n - 1 and (a[i] > a[i + 1] and a[i] > a[i - 1]))):
#         output.append(a[i])
# print(output)


# # make simple list without recursion
# mylist = [1,2,3,[4,5]]
# stack = [mylist]
# new_list = []
#
# while stack:
#     current = stack.pop()
#     if isinstance(current,list):
#         stack.extend(reversed(current)) # to preserve the order use reversed and extend for merge with existing list
#     else:
#         new_list.append(current)
# print("new_list==========>",new_list)



# ===== count of 1 to 0 and 1 will be shift from original position
# to next position then count it =============================

# a = [1, 0, 1, 0, 0, 1, 0]
# # output = 4
# jump = 0
# for i in range(0, len(a) - 1):
#     if a[i] == 1 and a[i + 1] == 0:
#         jump += 1
#         a[i + 1] = a[i]
#
# print(jump)






# # ===== find maximum 1 consecutive from list =======
# a = [0,0,0,1,1,0,1,1,1,1,0,1,1]
# count = 0
# max_count = 0
# for i in a:
#     if i==1:
#         count=count+1
#         if count>max_count:
#             max_count = count
#     else:
#         count = 0
# print(max_count)


# ====== find max consecutive starting and ending index =====
# a = [0,0,0,1,1,0,1,1,1,1,0,1,1]
# count = 0
# max_count = 0
# max_start_index, max_end_index = -1,-1
# for index, i in enumerate(a):
#     if i == 1:
#         if count == 0:
#             start_index = index
#         count = count+1
#         if count>max_count:
#             max_count = count
#             max_start_index = start_index
#             max_end_index = index
#     else:
#         count = 0
# print(max_start_index, max_end_index)



# part 2: coding

# # # ==== highest order frequecy first duplicate and then unique ======
# input = [1,7,7,7,2,2,5,4,4,4,4,4,4,3]
# # output = [4, 4, 4, 4, 4, 4, 7, 7, 7, 2, 2, 1, 3, 5]
#
# unique_list = []
# duplicate_list = []
#
# for i in input:
#     if input.count(i)>1:
#         duplicate_list.append(i)
#     else:
#         unique_list.append(i)
# result = sorted(duplicate_list, key=lambda x: -duplicate_list.count(x))+unique_list
# print(result)

# ====== sorted method in python which is very important  ======
# ===== sorted method always return list =================
# ===== sort the list asending order =====
# a = [4,5,3,1,2]
# print(sorted(a))
# ======= sorting in descending order ===
# print(sorted(a,reverse=True))

# # ======= sorting with string length ======
# a = ["apple","banana","chi"]
# print(sorted(a,key=len))

# # ===== sorting case-insensivity =========
# a = ["chi","banana","Apple"]
# print(sorted(a,key=str.lower))

# ====== sorting list of tuple by second element asending ===============
# a = [(1,3),(2,2),(4,1)]
# print(sorted(a,key=lambda x:x[1]))

# # ====== sort by last digit of element of list =======
# a = [25,45,12,34,11]
# print(sorted(a,key= lambda x:x%10))

#====== sort the list of dict according to value of age ======
# a = [{"name":"priya","age":34},{"name":"suraj","age":23}]
# b = sorted(a,key=lambda x:x["age"])
# print(b)

# === sort the dict according to the key ===== vimp
# a = {"name":"priya","age":34, "location":"pune"}
# b = dict(sorted(a.items()))
# print(b)

# # ======= sorting list of dict according to key of dict ===== vvimp
# a = [{"name":"priya","age":34, "location":"pune"},{"name":"suraj","age":32, "location":"jalgao"}]
# b = [dict(sorted(i.items())) for i in a]
# print(b)

# ==== sort the list of dict according to key of dict and it should work for nested dict ======
# ==== using recursive we can achieve it ========
# a = [{'name':'priya','age':34, 'location':{'b':10,'a':20}}]
#
# def sort_dict(mydict):
#     if isinstance(mydict,dict):
#         sort_data = sorted(mydict.items())
#         sorted_dict = {k:sort_dict(v) for k,v in sort_data}
#         return sorted_dict
#     return mydict
#
# output = [sort_dict(i) for i in a]
# print("output===>",output)

# a = [("suraj", 3, 4), ("priya", 6, 5)]
# for i in range(len(a)-1):
#     for j in range(len(a)-1):
#         if a[j] > a[j+1]:
#            a[j],a[j+1] = a[j+1],a[j]
# print(a)



# # ======= most important for nested for loop solution ===
# rows, cols = 5, 4  # Rows × Columns (here we can take len(list or str)
# for k in range(rows * cols):  # Total 24 elements
#     i = k // cols  # Row index (integer division means it will give int val in quotient)
#     j = k % cols   # Column index (it will give positive int value in remider)
#     print(i,j)     # this will help you for avoid nested for loop

# # == addition of any two number that addition match with output and its index =====
# a = [1,10,6,12,8]
# output = 22
# # output_index = 1,3
# x,y = None,None
# row,col = len(a),len(a)
# for k in range(row*col):
#     i = k//col    # int of quotient
#     j = k%col     # int of reminder
#     if a[i]+a[j]==output:
#         x,y = a.index(a[i]),a.index(a[j])
#         print("sum of input indexes : ", x, y)
#         break


#


# ========= write a function to return sorting dict without inbuilt sort method ========
#infogain
# a = {1:'Rohit', 4:"Rahul",5:"Rishabh",3:"virat",2:"Shumman"}
# a = dict(sorted(a.items())) # with inbuilt
# def sort_fun(mydict): #without inbuilt
#     mylist = []
#     for k,v in mydict.items():
#         mylist.append(k)
#     for i in range(len(mylist)-1):
#         for j in range(len(mylist)-1):
#             if mylist[j]>mylist[j+1]:
#                 mylist[j],mylist[j+1] = mylist[j+1],mylist[j]
#     new_dict = {i:mydict.get(i) for i in mylist}
#     return new_dict
# print(sort_fun(a))

# ======== # Altimetric ==================






# ===================================================

# data = {
#     "a": 1,
#     "b": {
#         "c": 2,
#         "d": {
#             "e": 3,
#             "f": 4
#         }
#     },
#     "g": {
#         "h": 5
#     }
# }


# Output :
# {
#     "a": 1,
#     "b.c": 2,
#     "b.d.e": 3,
#     "b.d.f": 4,
#     "g.h": 5
# }
# ===============================================================================

# 1. upto 0 we need decrement by kth value and after 0 we need to increment by kth value upto nth value
# n = 15
# k = 5
# output = [15, 10, 5, 0, 5, 10, 15]
#
# i = n
# result = []
# while i > 0:
#     result.append(i)
#     i = i - k
#
# while i <= n:
#     result.append(i)
#     i = i + k
#
# print(*result)  # unpacking the list
# ==================== 2. make nasted key as single key in a dict with single value =================
# data = {
#     "a": 1,
#     "b": {
#         "c": 2,
#         "d": {
#             "e": 3,
#             "f": 4
#         }
#     },
#     "g": {
#         "h": 5
#     }
# }


# output=
# {
#     "a": 1,
#     "b.c": 2,
#     "b.d.e": 3,
#     "b.d.f": 4,
#     "g.h": 5
# }


# def myfun(data, parent_key=""):
#     output = {}
#     for k, v in data.items():
#         new_key = parent_key + "." + k if parent_key else k
#         if isinstance(v, dict):
#             new_dict = myfun(v, new_key)  # when we call recursively then parent_key are update every time
#             output.update(new_dict)
#
#         else:
#             output[new_key] = v
#
#     return output
# print(myfun(data))





