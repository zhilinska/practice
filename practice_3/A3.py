def price(volume):
    if volume <= 300:
        return 21
    if volume <= 600:
        return price(300) + 0.06 * (volume - 300)
    if volume <= 800:
        return price(600) + 0.04 * (volume - 600)
    return price(800) + 0.025 * (volume - 800)

while True: #цикл будет просить ввести значения, пока пользов. не введет правильные данные
    try:
        prev_val = int(input('введите предыдущее значение: '))
        cur_val = int(input('введите текущее значение: '))
        if prev_val > 9999 or cur_val > 9999: #область значений счетчика
            print('введите значение до 9999')
        else:
            break
    except: #если польз. введет строку 
        print('введите цифорки')
if prev_val > cur_val: #если счетчик обнулился
    cur_val += 10000
used = cur_val - prev_val

cost = price(used)
if used != 0:
    avg = round(cost / used, 2)
else:
    avg = "фикс цена"
print('предыдущее: ', prev_val, ' текущее: ', cur_val, ' использовано: ', used, ' к оплате: ', cost, ' сред. цена m^3: ', avg)