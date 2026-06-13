d = {}
yes_or_no = "yes"
while yes_or_no != "no":
    name = input("What is your name? ")
    bid = int(input("What is your bid? "))
    d[name] = bid
    print("\n" * 100)
    yes_or_no = input("Are there any other bidders? Type 'yes' or 'no'. ")
    
print(f"The winner is {max(d, key=d.get)} with a bid of ${d[max(d, key=d.get)]}.")

for i in d:
    print(f"{i} bid ${d[i]}.")
    
