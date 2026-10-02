# converte days into week , year and days

# take a days as a input
days = int(input("Enter numbers of days"))

weeks = days//7
weekday = days % 7
years = days//365
yearday = days % 365


print("weeks are",weeks,"and",weekday,"AND","years are",years,"and",yearday)
