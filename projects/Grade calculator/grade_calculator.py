name= input("Enter ur name:")
mark1 =float(input("Enter ur mark in subject 1 out of 100:"))
mark2 =float(input("Enter ur mark in subject 2 out of 100:"))
mark3 =float(input("Enter ur mark in subject 3 out of 100:"))
Total = mark1 + mark2 + mark3
Avg = Total/3
print("Name:",name)
print("Subject 1 mark:",mark1)
print("Subject 2 mark:",mark2)
print("Subject 3 mark:",mark3)
print("Total marks:",Total)
print("Average marks:",Avg)
if(Avg>=90):
    print("grade: A")
elif(Avg>=80):
    print("grade: B")
elif(Avg>=70):
    print("grade: C")
elif(Avg>=60):
    print("grade: D")
else:
    print("grade: F")
if(0<=mark1<=100 and 0<=mark2<=100 and 0<=mark3<=100):
    print("All marks are valid")
else:
    print("One or more marks are invalid")