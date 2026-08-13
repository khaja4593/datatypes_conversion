Python 3.14.7 (tags/v3.14.7:823f032, Aug  5 2026, 10:51:32) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #conversion datatypes
>>> #int
>>> int(9)
9
>>> int(9.0)
9
>>> int("khaja")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("khaja")
ValueError: invalid literal for int() with base 10: 'khaja'
>>> int(8+7j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(8+7j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> int(True)
1
>>> int(False)
0
>>> 
>>> #float
>>> float(8)
8.0
>>> float(7.0)
7.0
>>> float("shaik")
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float("shaik")
ValueError: could not convert string to float: 'shaik'
>>> 
>>> fl
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    fl
NameError: name 'fl' is not defined
float(4+6j)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    float(4+6j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(true)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    float(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
float(True)
1.0
float(False)
0.0


#string




strstr
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    strstr
NameError: name 'strstr' is not defined

str(1)
'1'

str(10.9)
'10.9'
str("shaik"
    str(3+7j)
    
SyntaxError: '(' was never closed
str("shaik"
    str(3+7j)str("shaik"
        str(3+7j)
                 
SyntaxError: '(' was never closed
str("khaja")
                 
'khaja'
str(7+8j)
                 
'(7+8j)'
str(True)
                 
'True'
str(False)
                 
'False'
#complex
                 
complex(1)
                 
(1+0j)
complex(10.0)
                 
(10+0j)
complex("khaja")
                 
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    complex("khaja")
ValueError: complex() arg is a malformed string
complex(10+6j)
                 
(10+6j)
complex(True)
                 
(1+0j)
complex(False)
                 
0j
#boolean
                 
bool(1)
                 
True
bool(10.0)
                 
True
bool("khaja")
                 
True
bool(50+8j)
                 
True
bool(True)
                 
True
bool(False)
                 
False
