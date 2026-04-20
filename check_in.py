student_names = (["luke", "martin", "amanda", "malvic", "cherish"])
name = input("Enter your name: ")
print(f"welcome {name}!")
if name in student_names:
    print(f"present")
else:
    print(f"absent")