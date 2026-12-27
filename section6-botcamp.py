points = [40, 75]
print(points[0])

scores = {'nika': 40,'ali': 75}
print(scores['nika'])
print(scores['ali'])

scores['sara'] = 60
scores['mina'] = 25
print(scores)
print(len(scores))
scores['ali'] = 85
print(scores['ali'])

if 'sara' in scores:
    print(scores['sara'])
else:
    print("sara not scores")
print("end")

print('iman' in scores)

pervious = scores.get(103, 0)
print(pervious)
print(pervious in scores)

for player, points in scores.items():
    if points > 70:
        print(player,points)

player = 'sara'        
newPoints = 15
pervious = scores.get(player, 0)
print('before: ', pervious)
scores[player] = pervious + newPoints
print('after: ', scores[player])

player = 'sahar'
newScore = 20
scores[player] = scores.get(player, 0) + newScore
player = 'mina'
newScore = 25
scores[player] = scores.get(player, 0) + newScore
for player, points in scores.items():
        print(player,points)
        
history = [8, 22, 5, 15]
totals = {'omid': 0}
for points in history:
    totals['omid'] = totals.get('omid', 0) + points
print(history[3])
print(totals['omid'])