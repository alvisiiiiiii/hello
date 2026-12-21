def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if number <=0:
       raise ValueError("Classification is only possible for positive integers.")
    prime_factors = []
    for i in range (1,number):
        if number % i == 0:
          prime_factors.append(i)

    total = 0
    for factor in prime_factors:
        total = total + factor

    if total == number:
        return ('perfect')
    elif total > number:
        return ('abundant')
    elif total < number:
        return ('deficient')
    