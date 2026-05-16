Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> s="python"
>>> s
'python'
>>> s="python programming"
>>> S
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    S
NameError: name 'S' is not defined. Did you mean: 's'?
>>> s
'python programming'
>>> s[1]
'y'
>>> s[-1]
'g'
>>> s[:]
'python programming'
>>> s[4:]
'on programming'
>>> S[:4]
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    S[:4]
NameError: name 'S' is not defined. Did you mean: 's'?
>>> s[:4]
'pyth'
