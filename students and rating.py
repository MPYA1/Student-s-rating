name_dict={}
Above_average={}
below_average={}
eq_dict={}
count=int(input("How many students do you have?"))
for _ in range(count):
    name=input("Please enter student's name:").lower()
    if name in name_dict:
        print("Name is there please try again!!!")
        continue
    score=float(input("Student's score:"))
    if score>=20 or score<=0:
            print("Fool your self")
            continue
    name_dict.setdefault(name,score)
average=sum(name_dict.values())/len(name_dict)
for k,v in name_dict.items():
    if v > average:
        Above_average.setdefault(k,v)
    elif v == average:
        eq_dict.setdefault(k,v)
    else:
        below_average.setdefault(k,v)
print("Above average:",Above_average)
print("Equal to average:",eq_dict)
print("below average:",below_average)
print("The Average is:",round(average,2))
