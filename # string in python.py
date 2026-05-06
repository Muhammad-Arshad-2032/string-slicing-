# string in python 
str1="this my laptop"
str2='''this is my laptop's'''
print(str1,str2)
# new line 
str3="this my laptop \nthis my laptop"
print(str3)
# for tab
str4="this my laptop\tthis my laptop"
print(str4)
# indexing in string
str5='python'
ch=str5[2]
print(ch)
ch1=str5[2:5]
print(ch1)
ch2=str5[0::2] # start from zero and take every 2nd charactor 
print(ch2)
ch3=str5[1:2:4] # start from 1 index and the index 2 stop and step is 4 index 
print(ch3) # only print y becz the start index is y 2 index stop in python the stop index are not include and the space (4) not fill the reqiremnt 
# negitive indexing 
ch4=str5[-1:-4] # must by give that the strat index are greater then the stop index index other wiese 1
print(ch4)
ch5=str5[-5:-4] 
print(ch5)