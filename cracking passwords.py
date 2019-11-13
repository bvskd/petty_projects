#import numpy as np
import string
import random
import getpass as pword
import time

start_time = time.time()

user = pword.getuser()
print('Please enter password!!')
password = pword.getpass('\nuser:' + user + '\nPassword:')
password = list(password)
checkers = list(string.printable)
random.shuffle(checkers)
#
#guess = []
#
#for p in password:
#    if(p in checkers):
#        guess.append(p)
#        
#final_guess = ''
#final_guess = final_guess.join(guess)


pass_len = len(password)

guess = ''

while(password != guess):
    for i in range(pass_len):
        guess += checkers[random.randint(0,len(checkers) - 1)]

end_time = time.time()
print('Password Cracked:' + guess)
print('Program ran for:' + (end_time-start_time))