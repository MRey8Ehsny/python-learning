#tuple
result = (30,30,20)
print(result)
print(result[2])
result = (40,30)
print(result)

results = [25,10]
results[0] = 30
results[1] = 20
final = (results[0], results[1])
print(final)

check =("sara")
print(type(check))
print(type(result))
check =("sara", )
print(type(check))

players = [
    ("sara", 90, 2),
    ("ali", 85, 2),
    ("nika", 80, 1),
    ("reza", 75, 3)
]
for name,score,level in players:
    if score >= 80 and level == 2 :
        print(name)
        
scores = [48, 52]
print("befor:", scores)
scores[0] = 52
final = (scores[0], scores[1])
print(scores)
print(final)
if final[0] > final[1]:
    print("win player1")
elif final[0] == final[1]:
    print("draw")
else:
    print("win player2")