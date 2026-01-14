def palin(r):
    e=len(r) -1
    a=0
    while a<e:
        if (r[a]!=r[e]):
            return False
        a+=1
        e-=1
    return True

r=(2,5,5,2,2.5,5.2)

if (palin(r)):
    print('It is a FlipFlop!')
else:
    print('It is not a FlipFlop!')    
        
        
        