a=int(input("enter the student attendance out of 100"))
mc=input("does the student had a medical cause? y or n")

if a<75:
 if mc=="y" :
  print("the student is allowed")
 else:
   print("student is not allowed")
else:
 print("the student is allowed")   