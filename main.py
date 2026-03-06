empty_list=[]
print(empty_list)


numbers=[1, 2, 3, 4, 5]
print(numbers)

x=[1,2,3]*2
print(x)

alist=[100, 200, 300, 400, 500]
rev_alist=alist[::-1]
print(rev_alist)

list=['abc','cfc','xwz','aba','1221']
count=0
res_list=[]
for i in list:
    if len(i) >2 and i[0]==i[-1]:
        count= count+1
        res_list.append(i)
print("list of words that meet the condition:\n",res_list)
print("number of words that meet the condition:\n",count)


l=[1, 2, 3, 4, 5]
print("original list:",l)

sum=0
for i in l:
    sum=sum+i
print("sum of the list:",sum)

avg=sum/len(l)
print("average of the list:",avg)
l.sort()
print("sorted list:",l)

print("smallest element:",l[0])
print("largest element:",l[-1])