num=int(input("Enter month number:"))
match num:
  case 1|3|5|7|8|10|12:
    print(f"Month {num} has 31 days")
  case 4|6|9|11:
    print(f"Month {num} has 30 days")
  case 2:
    print(f"Month {num} has 28 days")
  case _:
    print(f"Month {num} is invalid")
