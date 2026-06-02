month_days=[0,31,28,31,30,31,30,31,31,30,31,30,31]

def leap_year(year):
    if year%4==0 and (year%100!=0)or (year%400==0):
        return True
    else:
        return False
def month_year(year,month):
    if not 1<=month<=12:
        return 'invalid month'
    if month==2 and leap_year==True:
        return 29
    else:
        return month_days[month]

print(leap_year(2020))
print(month_year(2024,2))


