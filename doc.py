my_tuple=("Mehrab",7,12,5.5)
print(my_tuple)

print(len(my_tuple)) #length len()
for i in my_tuple:
    print(i)



print(my_tuple[0])#indexing

my_list=["Mehrab",7,12,5.5]
print(my_list)
my_list.append("python")
print(len(my_list))
for i in my_list:
    print(i)




def plaind(r):
    e = len(r) -1
    s = 0
    while(s<e):
        if(r[s]!+r[e]):
           if(r[s]!=r[e]):
             return False
            s+=1
            e-=1
    return True
r = (1,2,3,3,2,1)

if(plaind(r)):
    print("palindrume")
else:
    print("not palindrume")
























