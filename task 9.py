#given a number
#create a dictionary where keys are each digit values are text version of each digit
#eg;2345 output-{'2':two,'3':three,'4,:four,'5':five}

num = 23456789

result = {d: ['zero','one','two','three','four','five','six','seven','eight','nine']

[int(d)] for d in str(num)}

print(result)

