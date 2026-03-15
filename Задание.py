q, w = 0, 1
e = list()
r = input().split()
e.append(q)
e.append(w)
a = list()
while True:
    y = q + w
    e.append(y)
    q, w = w, y
    if y >= int(r[1]):
        break
for i in e:
    if i >= int(r[0]) and i <= int(r[1]):
        a.append(i)
if len(a) == 0:
    print('В заданном диапазоне нет чисел Фибоначчи')
else:
    print(*a)
    
