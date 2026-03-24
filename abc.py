lst1 = [1, 2, 3, 4, 5]
lst2 = [6, 7, 8,]
lst3 = [9, 10, 11, 12]
union_lst = []

for i in lst1:
    if i not in union_lst:
        union_lst.append(i)

for i in lst2:
    if i not in union_lst:
        union_lst.append(i)

for i in lst3:
    if i not in union_lst:
        union_lst.append(i)

print(union_lst)
