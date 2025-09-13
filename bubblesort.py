my_list=[1,5,2,6,3,7,4]
my_list.sort(reverse=True)#sorts in descending order
print(my_list)
my_list.sort(reverse=False)#sorts in ascending order
print(my_list)
list1=[1,10,5,4,2,6,3,7,8,9]
#bubblesort
for i in range(0,len(list1)):
    for j in range(i,len(list1)):
        if list1[i]>list1[j]:
            list1[i],list1[j]=list1[j],list1[i]
print(list1)
#insertion sort.py
#time complexity is how long a code takes time to sort
list2=[1,5,2,6,3,7,4,8]
for i1 in range(0,len(list2)):
    min_element=100000000000000
    min_location=-1
    for j1 in range(i1,len(list2)):
        if min_element>list2[j1]:
            min_element=list2[j1]
            min_location=j1
            list2[i1],list2[j1]=list2[j1],list2[i1]
print(list2)