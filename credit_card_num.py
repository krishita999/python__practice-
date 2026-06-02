def check_normal_num():
    import re
    print('____enter the number in normal system____')
    num=input('enter your number: ')
    pattern= r"^34\d{16}$"
    if len(num)!=16:
        print('incorrect card number ')
    elif not re.fullmatch(pattern,num):
        print('''invalid card number:''')
    else:

        if re.search(r'(\d)\1\1\1',num):
            print('invalid card number (repeated digits')
        else:
            print('correct card number')


def check_hyphen_num():
    import re
    print('____enter the number in hyphen system____')
    num=input('enter your number: ')
    pattern= r"^\d{4}-\d{4}-\d{4}-\d{4}$"
    if not re.fullmatch(pattern,num):
        print('''invalid card number:
        it should be in the following format:
        ****-****-****-**** ''')
    else:
        clean = num.replace('-', '')

        if re.search(r'(\d)\1\1\1', clean):
            print('invalid card number (repeated digits)')
        else:
            print('correct card number')


print('''in which pattern you want to check
          1. Hyphen system 
          2. normal system ''')
system=int(input('enter your choice:'))
if system==1:
    check_hyphen_num()

elif system == 2:
    check_normal_num()

else:
    print('invalid choice')
    
