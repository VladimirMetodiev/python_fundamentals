from decimal import Decimal, getcontext, localcontext

# Контекстът определя глобалните правила и настройки за точност и закръгляне.

# Проверка на текущия контекст
print(getcontext())

# prec - Брой значещи цифри
# rounding - Начин на закръгляне
# Emin и Emax - Границите на експонента
# flags - Флагове за настъпили събития
# traps - Изключения, които се хвърлят при определени събития

# Промяна на глобалния контекст
getcontext().prec = 10 # прецизност до 10 значещи цифри
result_1 = Decimal('11') / Decimal('7')
print(result_1) # 1.571428571

# Локален контекст (не се променя глобалния контекст)
with localcontext() as ctx:
    ctx.prec = 50
    local_result = Decimal('1') / Decimal('7')
    print(local_result) # 0.14285714285714285714285714285714285714285714285714

# След локалния контекст, точността се връща към 10 значещи цифри
result2 = Decimal('1') / Decimal('7')
print(result2) # 0.1428571429
