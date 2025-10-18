units=int(input("enter your units per month"))

if units<=50 :
 charge=units*2.5
 tax=3

elif units<=100:
 charge=((units - 50)*3.5)+(50*2.5)
 tax=4
elif units<=150:
 charge= ((units-100)*4.5)+(50*2.5)+(50*3.5)
 tax=5
else: 
 charge= ((units-150)*5.5)+(50*2.5)+(50*3.5)+(50*4.5)
 tax=8

print(charge+tax)