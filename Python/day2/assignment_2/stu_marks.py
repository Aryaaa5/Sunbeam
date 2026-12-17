def marks():
    mark=int(input("Enter students marks: "))
    print(f"students marks : {mark}")
    if mark >= 90:
        print(f"Grade A")
    elif mark >= 75:
        print(f"Grade B")
    elif mark >= 50:
        print(f"Grade C")
    else:
        print(f"FAIL")
marks()











