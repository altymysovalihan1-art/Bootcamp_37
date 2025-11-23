#
# import datetime
# from datetime import datetime, date, timedelta, time, tzinfo, timezone


#
# import datetime import datetime date
# from datetime import timezone
#
# print(datetime.datetime.now())

# now_uts = timezone.uts
# print(now_uts)
# bishkek = datetime.datetime.now()


from datetime import datetime, date, timedelta, time, tzinfo, timezone
#
# import datetime import datetime
#
# al = input("Введите дату рождения (): ")
# d = datetime.strftime(al, "%Y, %m-%d").date()
# print(f"Введеная дата: {d}")
#
# date_only = d.date()
# print("fТолько дата: {date_only")



from datetime import datetime, date
#
# birthday_str = "12.03.2009"
#
# birthday = datetime.strptime(birthday_str, "%d.%m.%Y").date()
#
# today = date.today()
#
# next_birthday = date(today.year, birthday.month, birthday.day)
#
# if next_birthday < today:
#     next_birthday = date(today.year + 1, birthday.month, birthday.day)
#
# days_left = (next_birthday - today).days
#
# print(f"Сегодня: {today}")
# print(f"Следующий день рождения: {next_birthday}")
# print(f"До дня рождения осталось {days_left} дней")


from datetime import date, datetime, timedelta

age = lambda b: date.today().year - int(b[:4]) - ((date.today().strftime("%m-%d") < b[5:]))
print(age("2009-03-12"))


def compare_dates(d1, d2):
    if d1 < d2:
        return f"{d1} раньше {d2}"
    elif d1 > d2:
        return f"{d2} раньше {d1}"
    else:
        return "Даты одинаковы"
print(дата)