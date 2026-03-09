# Lambda Calculus "Cheat Sheet" in Python
# (Functions are curried: f(a)(b) instead of f(a, b))

# =========
# Basics
# =========

I   = lambda x: x                           # Identity:        λx.x
K   = lambda x: (lambda y: x)               # Kestrel / True-ish: λx.λy.x
KI  = lambda x: (lambda y: y)               # Kite / False-ish:   λx.λy.y

# Function composition: B = λf.λg.λx.f (g x)
B   = lambda f: (lambda g: (lambda x: f(g(x))))

# Swap arguments: C = λf.λx.λy.f y x
C   = lambda f: (lambda x: (lambda y: f(y)(x)))

# Apply: A = λf.λx.f x  (same as I for application shape)
A   = lambda f: (lambda x: f(x))

# =========
# Church Booleans
# =========

TRUE  = K                                   # λt.λf.t
FALSE = KI                                  # λt.λf.f

NOT = lambda p: p(FALSE)(TRUE)              # λp.p FALSE TRUE
AND = lambda p: (lambda q: p(q)(p))         # λp.λq.p q p
OR  = lambda p: (lambda q: p(p)(q))         # λp.λq.p p q
IF  = lambda p: p                           # λp.λa.λb.p a b  (p already is selector)

# Helpers to view booleans in Python
to_bool = lambda p: p(True)(False)

# =========
# Church Numerals
# =========

ZERO = lambda f: (lambda x: x)              # 0 = λf.λx.x
SUCC = lambda n: (lambda f: (lambda x: f(n(f)(x))))  # succ = λn.λf.λx.f (n f x)

ONE   = SUCC(ZERO)
TWO   = SUCC(ONE)
THREE = SUCC(TWO)

ADD = lambda m: (lambda n: (lambda f: (lambda x: m(f)(n(f)(x)))))  # m+n
MUL = lambda m: (lambda n: (lambda f: m(n(f))))                    # m*n
POW = lambda b: (lambda e: e(b))                                    # b^e

# Convert Church numeral -> int
to_int = lambda n: n(lambda k: k + 1)(0)

# =========
# Pairs (Church pairs)
# =========

PAIR = lambda a: (lambda b: (lambda s: s(a)(b)))  # λa.λb.λs.s a b
FST  = lambda p: p(TRUE)                           # λp.p TRUE
SND  = lambda p: p(FALSE)                          # λp.p FALSE

# =========
# Predecessor, subtraction, comparisons
# =========
# Pred is the "standard" Church predecessor:
# pred n = fst ( n (λp. pair (snd p) (succ (snd p))) (pair 0 0) )
PRED = lambda n: FST(
    n(lambda p: PAIR(SND(p))(SUCC(SND(p))))(PAIR(ZERO)(ZERO))
)

SUB = lambda m: (lambda n: n(PRED)(m))             # m - n (floors at 0)

IS_ZERO = lambda n: n(lambda _: FALSE)(TRUE)       # n (λx.FALSE) TRUE
LEQ = lambda m: (lambda n: IS_ZERO(SUB(m)(n)))     # m <= n
EQ  = lambda m: (lambda n: AND(LEQ(m)(n))(LEQ(n)(m)))

# =========
# Fixed-point combinator (for recursion)
# =========
# Y combinator doesn't work in eager languages directly.
# Use Z combinator (applicative-order fixpoint):
Z = lambda f: (lambda x: f(lambda v: x(x)(v)))(lambda x: f(lambda v: x(x)(v)))

# Example: factorial over Church numerals
# fact = λn. if (is_zero n) 1 else n * fact(pred n)
FACT = Z(lambda fact: (lambda n:
    IF(IS_ZERO(n))
        (ONE)
        (MUL(n)(fact(PRED(n))))
))

# =========
# Demo (run this file)
# =========
if __name__ == "__main__":
    print("Booleans:", to_bool(TRUE), to_bool(FALSE))
    print("NOT TRUE:", to_bool(NOT(TRUE)))
    print("TRUE AND FALSE:", to_bool(AND(TRUE)(FALSE)))
    print("TRUE OR FALSE:", to_bool(OR(TRUE)(FALSE)))

    print("Numerals:", to_int(ZERO), to_int(ONE), to_int(TWO), to_int(THREE))
    print("2 + 3 =", to_int(ADD(TWO)(THREE)))
    print("2 * 3 =", to_int(MUL(TWO)(THREE)))
    print("2 ^ 3 =", to_int(POW(TWO)(THREE)))

    print("pred 3 =", to_int(PRED(THREE)))
    print("3 - 2 =", to_int(SUB(THREE)(TWO)))
    print("is_zero 0 =", to_bool(IS_ZERO(ZERO)))
    print("2 <= 3 =", to_bool(LEQ(TWO)(THREE)))
    print("2 == 3 =", to_bool(EQ(TWO)(THREE)))

    print("fact 4 =", to_int(FACT(SUCC(THREE))))   # 4! = 24
