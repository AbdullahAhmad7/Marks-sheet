Marks=int(input("Enter Marks Here:"))
if(Marks>=90):
    print("Grade A")
elif(Marks<=89 and Marks>=80):
    print("Grade B")
elif(Marks<=79 and Marks>=70):
    print("Grade C")
elif(Marks<=69 and Marks>=60):
    print("Grade D")
elif(Marks<=59 and Marks>=50):
    print("Grade E")
else:
    print("Invalid Marks")