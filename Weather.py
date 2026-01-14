weather=(1,0,0,1,1,1,0,0)

rainy=0
sunny=0

for i in range(0,8):
    if (weather[i]==0):
        rainy+=1
    else:
        sunny+=1
    
if sunny>rainy:
    print('Its hot weather!')
elif sunny==rainy:
    print('Its Great weather!')
        
else:
    print('It is very humid!')            