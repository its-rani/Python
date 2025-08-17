# lists=[1,2,3,1.1,2.2,"ram","sita"]
# print(lists)

# #acessing elements
# print(lists[1])
# print(lists[5])

# #slicing
# print(lists[0:4])
# print(lists[2:4:1])
# print(lists[0:5:2])
# print(lists[0:6:3])
# print(lists[1: : ])

#print lists using range 
# for i in range (0,10,1):
#     print(i)

# apple=list(range(4,9,1))
# print(apple)

# apple=range(4,9,2)
# print(apple)

# cat=range(10)
# for i in cat:
#     print(i)

# # print list with start,end and step
# list=range(5,10,2)
# for i in list:
#     print(i)

# append and update
apple=list(range(5,10))
print(apple)
apple.append(11)
print(apple)

# update index change
apple[3]=20
print(apple)

# update specific ele in lists
apple[2:3]=30,40
print(apple)

# /deleting //
del apple[2]
print(apple)

# remove 
apple.remove(5)
print(apple)