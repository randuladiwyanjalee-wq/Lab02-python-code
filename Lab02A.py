T=float(input("Enter temperature in celsius:"))
choice=str(input("Do you want to convert K or F?:"))
if choice==k:
    Tk=T+273.15
    print(f"The tmperature value in Kelvin is {Tk}")
else:
    Tf=(9/5)*T+32
    print(f"The tmperature value in Fahrenheit is {Tf}")
        
