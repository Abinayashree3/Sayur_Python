import sys

url = 'http://www.google.com'

split_by_dot = url.split('.')

if len(split_by_dot)<3:

    print("Invalid url")

    sys.exit(0)

if split_by_dot[0].startswith("http://")==False and split_by_dot[0].startswith("http://")==False and split_by_dot[0]!='www':

    print("Invalid url")

    sys.exit(0) 

print("Valid url") 