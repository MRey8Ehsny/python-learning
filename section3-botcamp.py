#conditional-----pastive,negetive
"""number1 = -10
number2 = 12
if number1 > 0 and number2 > 0 :
    print("Both number is passtive")
else:
    print("at least one number not passtive")
    
#conditiona2-----access
has_plus = False
has_pro = False
can_enter = has_plus or has_pro
print("access:" , can_enter)

#conditiona3-----blocked
is_blocked = False
print(not is_blocked)
if not is_blocked:
    print("Account is active")
    
#conditiona4-----ticket,blocked,age
age = 18
has_ticket = False
is_blocked = True
caN_enter = (age>=18 and has_ticket) and not is_blocked
print("you can enter:" , caN_enter)

#conditiona5-----taghsimMOhafezatshode
num1 = 0
num2 = 50
can_ratio = num2 != 0 and num1/num2 > 1
print(can_ratio)
if num2 != 0:
    print("result:" , num1/num2)
else:
    print("cannot divide by zero")

#conditional1-1-2-----input>100
nume1 = int(input("enter your number1:"))
nume2 = int(input("enter your number2:"))
your_number = nume1 >= 100 and nume2 >= 100
print("your number >100:", your_number)
your_number_Or = nume1 >= 100 or nume2 >= 100
print("your number >100:", your_number_Or)

#conditional1-3-----active
has_active = False
print("your active:" , not has_active)

#conditional1-4-----3Conditional
user_age = 13
has_register = True
has_block_account = True
has_modir = True
if (user_age >= 18 and has_register and not has_block_account) or has_modir :
    print("your account enter class room")
else:
    print("your account not enter class room")

#loop-----3numberpeymayesh
counter = 1
while counter <= 3 :
    print("counter" , counter)
    counter = counter + 1
print("finished")

#break-----input exit = stop
while True :
    command = input("type exit to stop:")
    if command == "exit" :
        break
    print(command)
print("goodbye")

#break-----6 not print in 100
for numberr in range (1,101):
    if numberr == 6 :
        break
    print(numberr)

#continue-----6 not print in 50
for numberr in range (1,51):
    if numberr == 6 :
        continue
    print(numberr)

#for-----1-5 sum
total = 0
for sum in range(1,6):
    total = total + sum
print("total:", total)

#for-----shomaresh macos
for i in range (3,0,-1):
    print(i)
print("-" * 15)

#continue-----even
for numer in range (1,17):
    if numer % 2 == 0:
        continue
    print (numer)

#continueWhile-----<=5
numm = 1
while numm <= 5 :
    if numm == 3:
        numm += 1
        continue
    print(numm)
    numm += 1

#While-----<=5
n = int(input("enter number:"))
while n >= 1 :
    print(n)
    n -= 1
    
#While-----password
password = "1234"
p = input(" ypur password:")
while p != password :
    p = input(" ypur password:")
print("corected")

#for-----odd
for ii in range (1,51):
    if  ii % 2==0:
        print(ii)

#for-----jadval * input
user = int(input("enter your number for * :"))
for x in range (1,11):
    print(user , "*" , x, "=", user * x)

#continiue-------mazrab3
for t in range (1,31):
    if t % 3 == 0 :
        continue
    print(t)"""
    
#LIST
scores = [18 , 20, 15, 17,19]
print(scores)

print(scores[0])

scores[0] = 8
print(scores)

scores.append(16)
print(scores)

scores.remove(8)
print(scores)

print (len(scores))

#list------print, average
total=0
for score in scores:
    total = total + score
print(total)
average = total / len(scores)
print(average)
for l in scores:
    print (l)
print (score)

print(scores[-1])

print(12 in scores)

#SORT
scores.sort()
print(scores)

scores.sort(reverse=True)
print(scores)

#SLISING
text = "reyhaneh"
print(text[:3])
print(text[3:])
print(text[::3])
print(text[:-1])
print(text[::-1])

#STRIP,REPLACE,SPLITE
t = input("enter your text: ")
clean_t = t.strip()
print("]" + clean_t + "]")
print(t .lower())
print(t .upper())
update_text = t.replace("hi" , "hello")
print(update_text)
List = t . split()
print(List)

#POP
scores_remove = scores.pop(2)
print(scores_remove)
print(scores)

#shomaregozari Units
task = ["riazi" , "farsi" , "moadelat" , "gosaste"]
for index in range(len(task)):
    print(index + 1 , "_" , task[index])
    
#function
def can_access(age, has_ticket, is_blocked) :
    return age >= 18 and has_ticket and is_blocked
allowed = can_access(20, True, False)
print("Access:", allowed)
print(can_access(16, True, False))

#sum odd
totall = 0
for number  in range (2, 9, 2):
    totall = total + number
print(totall)

##section4
#از لیست نمرها گزارش بنویس
scores = [12, 19, 14, 20, 17]
scores.append(10)
print("3 excercises last:", scores[-3:])
print("3 scores superior: ",sorted(scores, reverse=True)[:3])
print("2-4 excersises: ",scores[1:4])
print(scores[2:4])
print(scores[::2])
scores.sort()
print(scores)