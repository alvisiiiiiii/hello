def value(colors):
    color_code = {'black': 0,
'brown': 1,
'red': 2,
'orange': 3,
'yellow': 4,
'green': 5,
'blue': 6,
'violet': 7,
'grey': 8,
'white': 9
}
    translatedvalues = []
    for i in range(0,2):
        x = color_code[colors[i]]
        translatedvalues.append(str(x))
    return int(''.join(translatedvalues))
    
