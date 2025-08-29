

# def getAge(x):
#     return 2025 -x
#
# studBirthYear = [2000,1997,1999,2006,2007,1991]
# studAges = list(map(lambda x: 2025-x, studBirthYear))
# print(studAges)

while True:
    try:
        amount = int(input("enter the amount of goods: "))
        item_type =input("enter googds name: ")
        print(10 / amount)
    except (ValueError,ZeroDivisionError):
        amount = 1
    finally:
        print(f"aomunt = {amount}")
