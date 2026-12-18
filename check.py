from main import get_robot_status, can_start_mission

'''
def check_status(battery, expected_status):
    actual_status = get_robot_status(battery)
    assert actual_status == expected_status
    print(f"Проверка пройдена: заряд {battery}% = {actual_status}")

try:
    get_robot_status(101)
    assert False
except ValueError:
    print("Проверка пройдена: заряд батаре больше 100 вызвал ошибку!")

for i in range(100, 20, -1):
    check_status(i,"Готов к миссии")

for i in range(20, -1, -1):
    check_status(i,"Нужна зарядка")

try:
    get_robot_status(-1)
    assert False
except ValueError:
    print("Проверка пройдена: отрицательный заряд батареи вызвал ошибку!")
'''


def check_start(battery, task_energy, expected_start):
    actual_start = can_start_mission(battery, task_energy)
    actual_status = get_robot_status(battery)
    assert actual_start == expected_start
    print(f"Проверка пройдена: заряд {battery}% = {actual_status}, энергия миссии {task_energy}% = {actual_start}")

assert can_start_mission(80, 30) is True
assert can_start_mission(21, 20) is True
assert can_start_mission(20, 10) is False
assert can_start_mission(50, 70) is False
assert can_start_mission(0, 1) is False

'''
try:
    can_start_mission(101, 101)
except ValueError:
    print("Проверка пройдена: энергия мисии и заряд батареи больше 100 вызвали ошибку!")
else:
    raise AssertionError("Ожидалось исключение ValueError")

try:
    can_start_mission(-1, -1)
except ValueError:
    print("Поверка пройдена: отрицательная энергия мисии и заряд батареи вызвали ошибку!")
else:
    raise AssertionError("Ожидалось исключение ValueError")
'''

try:
    can_start_mission(-1, 10)
except ValueError:
    print("Проверка отрицательного заряда пройдена!")
else:
    raise AssertionError("Ожидалось исключение ValueError")

try:
    can_start_mission(101, 10)
except ValueError:
    print("Проверка заряда выше 100% пройдена!")
else:
    raise AssertionError("Ожидалось исключение ValueError")

try:
    can_start_mission(50, 0)
except ValueError:
    print("Проверка энергии миссии пройдена!")
else:
    raise AssertionError("Ожидалось исключение ValueError")

'''
try:
    can_start_mission(80, 30)
    assert True
except ValueError:
    print("Проверка пройдена: готов к миссии!")

try:
    can_start_mission(21, 20)
    assert True
except ValueError:
    print("Проверка пройдена: готов к миссии!")

try:
    can_start_mission(20, 10)
    assert False
except ValueError:
    print("Проверка пройден: недостаточный заряд батареи вызвал ошибку!")

try:
    can_start_mission(50, 70)
    assert False
except ValueError:
    print("Проверка пройдена: слишком высокая энергия миссии вызвала ошибку!")

try:
    can_start_mission(0, 1)
    assert False
except ValueError:
    print("Проверка пройден: недостаточный заряд батарие вызвал ошибку!")
'''

check_start(80, 30, True)