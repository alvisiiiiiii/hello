def line_up(name, number):
    numberlist = list(str(number))
    if len(numberlist) == 1:
       if number == 1:
          return (name + ', you are the 1st customer we serve today. Thank you!')
       elif number == 2:
          return (name + ', you are the 2nd customer we serve today. Thank you!')
       elif number == 3:
          return (name + ', you are the 3rd customer we serve today. Thank you!')
       else:
          return (name + ', you are the ' + str(number) + 'th customer we serve today. Thank you!')
    
    

    
    if numberlist[-1] == '1' and numberlist[-2] != '1':
       cardinal = str(number) + 'st'
    elif numberlist[-1] == '2' and numberlist[-2] != '1':
       cardinal = str(number) + 'nd'
    elif numberlist[-1] == '3' and numberlist[-2] != '1':
       cardinal = str(number) + 'rd'
    else:
       cardinal = str(number) + 'th'

    return (name + ', you are the ' + cardinal + ' customer we serve today. Thank you!')
 