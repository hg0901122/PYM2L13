def palindrome(val):
    end = len(val) - 1
    start = 0
    while start < end:
        if val[end] != val[start]:
            return(False)
        else:
            start += 1
            end -= 1
    return(True)
value = (1,2,3,4,4,3,2,1)
if palindrome(value) == True:
    print("The Tuple is Flip-Flop")
else:
    print("The Tuple is not Flip-Flop")