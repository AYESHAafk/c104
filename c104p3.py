print("selact your mode of transport:")
print("1. Car")
print("2. Bike")
abc=int(input("choice 1 or 2?"))

if abc == 1:
 print("which type of car?")
 print(" 1. economy")
 print("2. comfort")

 abc1=int(input("option 1 or 2"))
 if abc1 == 1:
  print("you have selected economy ride of car")

 else:
  print("you have selected comfort ride of car")

elif abc == 2:
 print("which type of bike?")
 print(" 1. economy")
 print("2. comfort")

 abc1=int(input("option 1 or 2"))
 if abc1 == 1:
  print("you have selected economy ride of bike")

 else:
  print("you have selected comfort ride of bike")
  
else:
 print("wrong choice")
 