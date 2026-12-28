scores = {
    101: 30,
    102: 50,
    103: 0
}
print(scores.keys())

print(list(scores.keys()))
print(list(scores.values()))

for player, points in scores.items():
    print(player, points)
    
for player in scores:
    print('id: ', player)
    print('score: ', scores[player])
    
players = scores.keys()
print(list(players))
scores[104] = 60
print(scores.keys())

scores[101] = 78
print(list(scores.values()))

if 101 in scores:
    print('changed:',scores[101])
else:
    print('no data')