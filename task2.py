# TODO Напишите функцию find_common_participants
def find_common_participants(first_group, second_group, separator=","):
    first = first_group.split(separator)
    second = second_group.split(separator)

    common = list(set(first) & set(second))
    common.sort()

    return common

participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"
result = find_common_participants(participants_first_group, participants_second_group, "|")
print(f"Общие участники: {result}")


# TODO Провеьте работу функции с разделителем отличным от запятой
group1 = "Иванов_Петров_Сидоров"
group2 = "Петров_Сидоров_Смирнов"
result2 = find_common_participants(group1, group2, "_")
print(f"Общие участники: {result2}")