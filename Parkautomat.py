# pro 1/4h = 0,25€
# nach 8h aufhören zu zählen (für die nächsten 24h)
# nach 24h weiter zählen
COUNTER = 0
counter = 0
def main():
    time = str(input("Stunde.Minuten:")) #asks the time
    hrose = time.split(".") #devide the to numbers
    #save those Numbers
    hours = int(hrose[0])
    mint = int(hrose[1])
    if mint > 59: #if no legal number acuer then loop
        print("Try again!")
        main()
    return hours, mint
hours, mint = main()
if hours <= 8: #if smaler than 8 than calculate the price imidietly
    price_hour = hours
    min = mint / 15 #1/4h
    price_min = min * 0.25 #price per 15min

    if price_min < 0.25:
        price_min = 0.25
    elif price_min < 0.50:
        price_min = 0.50
    elif price_min < 0.75:
        price_min = 0.75
    elif price_min > 0.75:
        price_min = 1.00


else:
    while hours >= 0:#for the condition Mr.buenger gave
        COUNTER += 1
        hours -= 8
        counter += 1
        hours -= 16

    hours1=COUNTER * 8
    price_hour = hours1
    min = mint / 15 #1/4h
    price_min = 0


diff=hours-COUNTER*8+counter*16

if diff <= 8: #if smaler than 8 than calculate
    min = mint / 15 #1/4h
    price_min = min * 0.25 #price per 15min
    price_hour -= 1

    if price_min < 0.25:
        price_min = 0.25
    elif price_min < 0.50:
        price_min = 0.50
    elif price_min < 0.75:
        price_min = 0.75
    elif price_min > 0.75:
        price_min = 1.00

price = price_hour + price_min
print("You have to pay: %.2f€" % price)
