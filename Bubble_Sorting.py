def Bubble(Ary):
    n=len(Ary)    
    for i in range(n-1):
        for j in range(n-i-1):
            if(Ary[j]<Ary[j+1]):
                temp=Ary[j]
                Ary[j]=Ary[j+1]
                Ary[j+1]=temp


ary=[9,2,7,3,10]
Bubble(ary)
print(ary)