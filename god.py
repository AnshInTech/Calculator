import os
if os.name == 'nt':
    os.system('cls')
logo = """
 _____________________
|  _________________  |
| | ANSH         0. | |  .----------------.  .----------------.  .----------------.  .----------------. 
| |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
|  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
| | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
| |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
| | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
| |___|___|___| |___| | | |  \ `.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ `.___.'\  | |
| | 1 | 2 | 3 | | x | | | |   `._____.'  | || ||____|  |____|| || |  |________|  | || |   `._____.'  | |
| |___|___|___| |___| | | |              | || |              | || |              | || |              | |
| | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
| |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------' 
|_____________________|
"""
print(logo)
def add(n1 ,n2):
    j = n1 + n2
    return j
def sub(n1,n2):
    j= n1 - n2
    return j
def mul(n1,n2):
    j= n1*n2
    return j
def div(n1,n2):
    if n2==0:
        print("Not deflind")
    else:
        j= n1/n2
        return j

operation = {
    "+" : add,
    "-" : sub,
    "*" : mul,
    "/" : div,
}
num1 = float(input("enter your first number \n"))
for keys in operation:
    print(keys) 
operation_choice = input("do you want to  :")
num2 = float(input("enter your second number \n"))
j = operation[operation_choice]
answer_f = j(n1=num1,n2=num2)
print(f"{num1}  {operation_choice}  {num2} = {answer_f}")
game = True
while game:
    choice = input(f"Type 'y' to continue calculing with  previous result,or type 'n' to exit : \n")
    if choice == "y":
        operation_choice = input("pick anthor symbol : \n")
        num3 = float(input("enter your next number :"))
        i = operation[operation_choice]
        answer_s = i(n1=answer_f,n2=num2)
        print(f"{answer_f}  {operation_choice} {num3} = {answer_s}  ") 
    if choice == "n":
        print("Thanks for using calculator")
        game = False
