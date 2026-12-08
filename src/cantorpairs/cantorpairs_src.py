'''
Project started: mid Germinal 2023.
Current version: probably 1.3.1, early Brumaire 2026, 
  but see __version__ in __init__.py to be sure
Now pip-installable, since today. 
See README at `https://github.com/balqui/cantorpairs`.

Author: Jose L Balcazar, ORCID 0000-0003-4248-4528 
Copyleft: MIT License (https://en.wikipedia.org/wiki/MIT_License)

Ancillary functions for PReFScript, the Partial Recursive 
Functions lab; but not anymore a submodule, I moved it off
to handle it as a fully standard dependence.

Implements a slight variant of Cantor's pair / unpair functions;
adapted from `https://en.wikipedia.org/wiki/Pairing_function`
The dotted pair is a bijection between `NxN` and `N-{0}`:
the natural number zero is used as "nil".

See files cp_ex*.py for usage examples.

Recent progress attempting several paths for efficiency,
still testing around somewhat blindly.
'''

# ~ from functools import cache
# ~ from math import isqrt       # instead of math.sqrt

# ~ from collections import defaultdict

# ~ __version__ = ... moved to __init__.py

# ~ @cache
# ~ def _isqrt(n):
    # ~ "Formerly used to switch between various sqrt programs"
    # ~ return isqrt(n)

def nil():
	# ~ return list()
	return 0

def _is_nil(p):
    # ~ print("nil?", p, p == list())
    return p == nil()

def dp(x, y):
    return cons(x, y)



# BUEN INTENTO. PERO A VECES QUIERO UN PAR CON UN CERO A LA DERECHA
# QUE NO ES PARA MONTAR ENCIMA UNA SECUENCIA. Claude Bolling

# ~ def cons(x,y):
    # ~ if _is_nil(y) and x == 0:
        # ~ return y
    # ~ elif x == 0:
        # ~ return nil()
    # ~ elif y == 0:
        # ~ return (x, nil())
    # ~ else:
        # ~ return (x, y)

def cons(x,y):
    if _is_nil(y) and x == 0:
        return y
    else:
        return (x, y)

def pr_L(p):
    return _head(p)

def _head(p):
    if _is_nil(p):
        return 0
    else: 
        return p[0]

def pr_R(p):
    return _tail(p)

def _tail(p):
    if _is_nil(p):
        return p
    else: 
        return p[1]

def tup_e(*nums):
    '''
    nums: arbitrary quantity of numbers to encode the sequence;
    fall back into the iterable version, the tuple cast will do nothing
    '''
    return tup_i(nums)

def tup_i(nums):
    '''
    nums expected to be an iterable here;
    the reversed nature of the encoding needs to 
    expand it into a sequence;
    end of sequence (= empty sequence) encoded 
    by list() (NOT ANYMORE ZERO) in its role of nil, out of dotted pair range;
    NOTE: nums might allow already a reversed w/o cast to tuple!
    '''
    t = nil()
    for i in reversed(tuple(nums)):
        t = dp(i, t)
    print(f"tup_i: {seq(t)} {t}")
    return t

def s_tup(t, k):
    '''
    suffix tuple: t assumed a tuple of at least k components,
    return the suffix tuple from k-th on;
    t itself for k == 0, empty tuple if k larger than len of t
    '''
    # ~ print("at s_tup", t, k)
    if _is_nil(t):
        return t
    if k == 0: 
        return t
    return s_tup(pr_R(t), k-1)

def pr(t, k):
    '''
    projection function: get the k-th component;
    returns zero if k is too large
    '''
    # ~ if _is_nil(k):
    if k == list():
        "this should not happen"
        print("at pr (shouldn't happen!)", t, k)
        return pr_L(t)
    if _is_nil(stup := s_tup(t, k)): return 0
    return pr_L(stup)

def proj(t, k):
    '''
    projection function, alternative name
    '''
    return pr(t, k)

def seq(z):
    "list form of the sequence encoded by z"
    ls = list()
    while not _is_nil(z):
        ls.append(pr_L(z))
        z = pr_R(z)
    return ls




# ~ @cache
# ~ def _unpair(z):
    # ~ "uses local sq root"
    # ~ assert z > 0
    # ~ w = (_isqrt(8*(z - 1) + 1) - 1)//2
    # ~ t = (w*w + w)//2
    # ~ x = z - 1 - t
    # ~ return x, w - x

# ~ @cache
# ~ def dp(x, y):
    # ~ return ((x + y)*(x + y + 1))//2 + x + 1

# ~ def pr_L(z):
    # ~ if z == 0:
        # ~ return 0
    # ~ return _unpair(z)[0]

# ~ def pr_R(z):
    # ~ if z == 0:
        # ~ return 0
    # ~ return _unpair(z)[1]

# ~ def tup_e(*nums):
    # ~ '''
    # ~ nums: arbitrary quantity of numbers to encode the sequence;
    # ~ fall back into the iterable version, the tuple cast will do nothing
    # ~ '''
    # ~ return tup_i(nums)

# ~ def tup_i(nums):
    # ~ '''
    # ~ nums expected to be an iterable here;
    # ~ the reversed nature of the encoding needs to 
    # ~ expand it into a sequence;
    # ~ end of sequence (= empty sequence) encoded 
    # ~ by 0 in its role of nil, out of dotted pair range;
    # ~ NOTE: nums might allow already a reversed w/o cast to tuple!
    # ~ '''
    # ~ t = 0 
    # ~ for i in reversed(tuple(nums)):
        # ~ t = dp(i, t)
    # ~ # print(f"{seq(t)} {t}")
    # ~ return t

# ~ def sq_tup_i(nums):
    # ~ '''
    # ~ nums expected to be an iterable here;
    # ~ the reversed nature of the encoding needs to 
    # ~ expand it into a sequence;
    # ~ end of sequence (= empty sequence) encoded 
    # ~ by 0 in its role of nil, out of dotted pair range;
    # ~ NOTE: nums might allow already a reversed w/o cast to tuple!
    # ~ '''
    # ~ t = Sq()
    # ~ print(type(nums))
    # ~ print(dir(nums))
    # ~ if ('__reversed__' not in nums.__dir__()
         # ~ or '__len__' not in nums.__dir__()):
        # ~ "needs materialization"
        # ~ print("Materializing first...")
        # ~ nums = tuple(nums)
    # ~ p = len(nums) - 1
    # ~ for i in reversed(nums):
        # ~ if i != 0:
            # ~ t[p] = i
        # ~ p -= 1
    # ~ return t

# ~ @cache

# ~ def s_tup(t, k):
    # ~ '''
    # ~ suffix tuple: t assumed a tuple of at least k components,
    # ~ return the suffix tuple from k-th on;
    # ~ t itself for k == 0, empty tuple 0 if k larger than len of t
    # ~ '''
    # ~ if t == 0:
        # ~ "empty tuple or original k too large"
        # ~ return 0
    # ~ if k == 0:
        # ~ "full suffix"
        # ~ return t
    # ~ return s_tup(pr_R(t), k-1)

# ~ def pr(t, k):
    # ~ '''
    # ~ projection function: get the k-th component;
    # ~ returns zero (meaning end of tuple) if k is too large
    # ~ '''
    # ~ return pr_L(s_tup(t, k))

# ~ def proj(t, k):
    # ~ '''
    # ~ projection function, alternative name
    # ~ '''
    # ~ return pr(t, k)

# ~ def seq(z):
    # ~ "list form of the sequence encoded by z"
    # ~ ls = list()
    # ~ while z != 0:
        # ~ ls.append(pr_L(z))
        # ~ z = pr_R(z)
    # ~ return ls

# ~ class Sq(defaultdict):

	# ~ def __init__(self):
		# ~ defaultdict.__init__(self, int)
		# ~ int_equiv = None

# ~ print(sq_tup_i(range(-3, 3)))
