user_input1 = int(input("Put a uhmmm number i-ig..... "))
user_input2 = int(input("oughh... ok put another n-number ig..... "))
print("i tink is uhmm")
for weally in range(user_input1, user_input1 * user_input2 + 1, user_input1) :
    print(str(weally))

x = str(input("am i righ? "))

x = x.lower()
if x in ["yes", "y", "yea"]:
    print("yayyyy :)") 
if x in ["no","n","nah"]:
    print("ou :(")
elif x in []:
    print("guh")