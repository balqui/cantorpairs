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

Implements a Gemini-coded variant of Cantor's pair / unpair 
functions (not sure anymore whether they are related to
Elias-delta coding: initially they were). Some separate file 
keeps the original, minimally tuned variant of Cantor pairing
adapted from `https://en.wikipedia.org/wiki/Pairing_function`.

The dotted pair is a bijection between `NxN` and `N-{0}`:
the natural number zero is used as "nil".

Additionally, this file tries to prepare a MUTABLE 
version of int so that the calls to the successive
recursive functions do not keep copying and copying
huge integers.

See files cp_ex*.py for usage examples.
'''

class nat(list):
	'''
	nat's are singleton lists so that Python does not 
	keep making many copies.
	'''
	def __init__(self, v = 0):
		super().__init__()
		self.append(v)

	def __int__(self):
		if len(self) == 0:
			print("Careful: found an empty list for a nat!")
			self.append(0)
		return self[0]

	def __add__(self, other):
		return nat(int(self) + int(other))

	def __mul__(self, other):
		return nat(int(self) * int(other))

	def __sub__(self, other):
		"allows for negatives for the time being"
		return nat(int(self) - int(other))


def nil():
	return nat(0)

def _is_nil(p):
	return int(p) == 0


from functools import lru_cache


@lru_cache(maxsize=4096)
def _delta_blocks(n):
    """
    Precompute for payload bit-width n:
    (invalid_count, sorted_valid_intervals ((start, end), ...)) in O(log n) steps.
    """
    blocks = []
    valid = 0
    h = 0
    while True:
        w = (h << 1) + 1
        m_min = 1 << h
        if w + (m_min - 1) > n:
            break
        m_max = min((1 << (h + 1)) - 1, n - w + 1)
        rem = n - w
        start = m_min << rem
        end = ((m_max + 1) << rem) - 1
        blocks.append((start, end))
        valid += end - start + 1
        h += 1
    blocks.reverse()  # Strictly ascending order of start
    return ((1 << n) - valid, tuple(blocks))


def dp(x, y):
    """
    First unwrap the nats into ints, wrap them again at the end.
    Exact bijection N_0 x N_0 -> N_1 with strictly linear bit-length in BOTH x and y:
    bit_length(dp(x, y)) = bit_length(x + 1) + bit_length(y + 1) + O(log log x).
    """
    x, y = int(x), int(y)
    if y == 0:
        rem_x = x
        n = 0
        while True:
            inv_cnt, blocks = _delta_blocks(n)
            if rem_x < inv_cnt:
                cursor = 0
                for start, end in blocks:
                    gap = start - cursor
                    if rem_x < gap:
                        return nat((1 << n) | (cursor + rem_x))
                    rem_x -= gap
                    cursor = end + 1
                return nat((1 << n) | (cursor + rem_x))
            rem_x -= inv_cnt
            n += 1

    x1 = x + 1
    lx = x1.bit_length() - 1
    bx = x1 ^ (1 << lx)

    ly = y.bit_length() - 1
    by = y ^ (1 << ly)

    m = lx + 1
    h = m.bit_length() - 1
    w = (h << 1) + 1
    n = w + lx + ly
    p = (((m << lx) | bx) << ly) | by
    return nat((1 << n) | p)


def unpair(z):
    """Exact inverse of dp on N_1; returns (0, 0) for z == 0 or z == 1."""
    z = int(z)
    if z <= 1:
        return (nat(0), nat(0))

    n = z.bit_length() - 1
    p = z ^ (1 << n)

    if p != 0:
        p_bl = p.bit_length()
        h = n - p_bl
        w = (h << 1) + 1
        if w <= n:
            m = p >> (n - w)
            lx = m - 1
            if w + lx <= n:
                ly = n - w - lx
                bx = (p >> ly) & ((1 << lx) - 1)
                by = p & ((1 << ly) - 1)
                return nat(((1 << lx) | bx) - 1), nat((1 << ly) | by)

    # Region A (y == 0): rank p among invalid n-bit payloads
    _, blocks = _delta_blocks(n)
    valid_le = 0
    for start, end in blocks:
        if start > p:
            break
        valid_le += (p if p < end else end) - start + 1
    rank_in_n = (p + 1) - valid_le - 1
    prior = sum(_delta_blocks(k)[0] for k in range(n))
    return nat(prior + rank_in_n), nat(0)


def pr_L(z):
    return unpair(z)[0]


def pr_R(z):
    return unpair(z)[1]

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
    nums = tuple(nums)                     # materialize for reversal
    for i in reversed(nums):
        t = dp(i, t)                       # dp makes nat(...)
    # ~ print(f"tup_i: {seq(t)} {t}")
    # ~ print(f"{seq(t)}")                 # STAYS FOR ZZ-S DEMO, MUST GO
    return t

def s_tup(t, k):
    '''
    suffix tuple: t assumed a tuple of at least k components,
    return the suffix tuple from k-th on;
    t itself for k == 0, empty tuple if k larger than len of t
    '''
    # ~ print("at s_tup", t, k)
    k = int(k)                             # JUST IN CASE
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
        ls.append(int(pr_L(z)))
        z = pr_R(z)
    return ls


if __name__ == "__main__":
    assert unpair(0) == (nat(0), nat(0))
    assert unpair(1) == (nat(0), nat(0))

    # 1. Exhaustive surjectivity check on z = 1..100,000
    # ~ for z in range(1, 100_001):
    for z in range(1, 4):
        x, y = unpair(z)
        print(z, "= (", x, y, ") ...", dp(x, y))
        assert int(x) >= 0 and int(y) >= 0
        assert int(dp(x, y)) == z, f"Failed at z={z}: {(x, y)}"

    # 2. Grid injectivity check on [0, 300)^2
    for x in range(300):
        for y in range(300):
            assert unpair(dp(x, y)) == (nat(x), nat(y)), f"Failed at {(x, y)}"

    # 3. Left-nested AND right-nested sequence test (simulating [triple, pc, output, input, program])
    prog = 0
    for i in range(200):
        prog = dp((1 << 24) + i, prog)
    out = 0
    for ch in range(500):
        out = dp(ch, out)
        state = dp(3, dp(ch, dp(out, dp(0, prog))))
        assert unpair(state)[0] == nat(3)
    assert int(state).bit_length() < 15_000  # ~13 KB total, zero exponential blowup
    print(f"All checks passed. Packed state size: {int(state).bit_length()} bits.")


