m=int(input("Enter a numeric grade  (0-100):"))
print("1.SG")
print("2.PMG")
choice=int(input("Select the grading scheme you want to use(1 or 2):"))
if choice=="SG":
    if m>=90:
        print("Grade A")
    elif m>=80:
        print("Grade B")
    elif m>=70:
        print("Grade C")
    elif m>=60:
        print("Grade D")
    else :
        print("Grade F")
else:
    if m>=97:
        print("Grade A+")
    elif m>=93:
        print("Grade A")
    elif m>=90:
        print("Grade A-")
    elif m>=87:
        print("Grade B+")
    elif m>=83:
        print("Grade B")
    elif m>=80:
        print("Grade B-")
    elif m>=77:
        print("Grade C+")
    elif m>=73:
        print("Grade C")
    elif m>=70:
        print("Grade C-")
    elif m>=67:
        print("Grade D+")
    elif m>=63:
        print("Grade D")
    elif m>=60:
        print("Grade D-")
    else:
        print("Grade F")






