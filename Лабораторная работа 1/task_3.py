players = ["Маша", "Петя", "Саша", "Оля", "Кирилл", "Коля"]
first_players = players[::2]
second_players = players[::-2]
# индекс середины
quantity_players = len(players) // 2

first_team = players[:quantity_players]
second_team = players[quantity_players:]

print(first_team)
print(second_team)
