num = int(input("ENTER A NUMBER from 1 to 50"))
s  = 30
attempts = 5
while attempts <= 5:
 print("you have 5 attempts ")
 if s <= 15:
   print("ice cold temperature")
 elif s <= 25:
   print("cold temperature",)
 elif s <= 35:
   print("hot temperature")
 else: 
   print("very hot")
 if attempts <= 0:
   print("you loose the answer was 25" )
 else:
   print("congrats you got it!", end= "")