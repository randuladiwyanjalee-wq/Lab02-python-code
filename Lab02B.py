Re=float(input("Enter the Reynolds number(Re):"))
if Re<=2300:
    print("The fluid is in:Laminar Region")
elif Re<=4000:
    print("The fluid is in:Transition Region")
else:
    print("The fluid is in:Turbulent Region")

