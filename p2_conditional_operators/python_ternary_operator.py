# ПРИНЦИПНА СХЕМА
# <value_if_true> if CONDITION else <value_if_false>

age = 30
status = 'Allowed' if age >= 18 else 'Forbidden'
print(status)

season = 'summer'
holidays = 'We are going to the sea' if season.lower() == 'summer' else 'We are going to the mountains'
print(holidays)

# Тернарните оператори може да се вписват един в друг

usd_bgn = 1.65285
order = 'Stop order' if usd_bgn < 1.64 else 'Wait' if usd_bgn < 1.7 else 'Sell'
print(order)
