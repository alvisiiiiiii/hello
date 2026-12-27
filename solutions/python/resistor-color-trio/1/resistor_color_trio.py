def label(colors):
    colorlists = {'black': 
                  '0', 'brown': '1', 'red': '2', 'orange': '3', 'yellow': '4', 'green': '5', 'blue': '6', 'violet': '7', 'grey': '8', 'white': '9'}

    rvaluenozero = int (colorlists[colors[0]] + colorlists[colors[1]])
    rvaluewithzero = rvaluenozero * (10 ** int(colorlists[colors[2]]))

    if 0 <= rvaluewithzero <= 999:
       return (str(int(rvaluewithzero)) + ' ohms')
    elif 1000 <= rvaluewithzero <= 999999:
       return (str(int(rvaluewithzero / 1000)) + ' kiloohms')
    elif 1000000 <= rvaluewithzero <= 999999999:
       return (str(int(rvaluewithzero / 1000000)) + ' megaohms')
    elif 1000000000 <= rvaluewithzero <= 999999999999:
       return (str(int(rvaluewithzero / 1000000000))) + ' gigaohms'

        