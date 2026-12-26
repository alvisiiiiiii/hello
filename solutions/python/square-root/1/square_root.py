def square_root(number):
    point = number / 4 

    for i in range (0,11):
        point = float(0.5 * (point + number / point))

    return (int(point))
