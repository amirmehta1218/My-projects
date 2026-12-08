"""Tiny TI-BASIC simulator, enough to test ACTMATH.8xp off-calculator.

Usage: python3 tisim.py TOKENS.xml PROGRAM.8xp INPUT1 INPUT2 ...
Inputs are what you would type, in order (menu picks are 1-based numbers).
Runs until the program reaches the main menu again after one tool.
"""
import math
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction


# ---------- decode .8xp ----------
def load_display(xml):
    root = ET.parse(xml).getroot()
    d = {}

    def add(el, p=b""):
        for t in el.findall("token"):
            v = p + bytes([int(t.get("value")[1:], 16)])
            d[v] = t.findall("version")[-1].find("lang").get("display")
    add(root)
    for tb in root.findall("two-byte"):
        add(tb, bytes([int(tb.get("value")[1:], 16)]))
    return d


TWO = (0x5c, 0x5d, 0x5e, 0x60, 0x61, 0x62, 0x63, 0x7e, 0xaa, 0xbb, 0xef)


def decode(xml, path):
    d = load_display(xml)
    b = open(path, "rb").read()
    n = int.from_bytes(b[53:55], "little")
    t = b[55:55 + n][17:]
    t = t[2:2 + int.from_bytes(t[:2], "little")]
    lines, cur, i = [], [], 0
    while i < len(t):
        k = 2 if t[i] in TWO else 1
        if t[i] == 0x3f:
            lines.append(cur); cur = []
        else:
            cur.append(d[t[i:i + k]])
        i += k
    lines.append(cur)
    return lines  # list of token-display lists


# ---------- expressions ----------
FUNCS = {"sin(": lambda x: math.sin(math.radians(x)),
         "cos(": lambda x: math.cos(math.radians(x)),
         "tan(": lambda x: math.tan(math.radians(x)),
         "cos⁻¹(": lambda x: math.degrees(math.acos(x)),
         "log(": math.log10, "ln(": math.log, "√(": math.sqrt,
         "₁₀^(": lambda x: 10 ** x, "abs(": abs,
         "int(": math.floor, "sum(": sum, "dim(": len,
         "mean(": lambda L: sum(L) / len(L),
         "median(": lambda L: (sorted(L)[(len(L) - 1) // 2] + sorted(L)[len(L) // 2]) / 2,
         "max(": lambda *a: max(a[0]) if len(a) == 1 else max(a),
         "min(": lambda *a: min(a[0]) if len(a) == 1 else min(a)}


def ew(f, a, b):
    if isinstance(a, list) and isinstance(b, list):
        return [f(x, y) for x, y in zip(a, b)]
    if isinstance(a, list):
        return [f(x, b) for x in a]
    if isinstance(b, list):
        return [f(a, y) for y in b]
    return f(a, b)


class Parser:
    def __init__(self, toks, env):
        self.t, self.i, self.env = toks, 0, env

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def take(self, x=None):
        tok = self.peek()
        if x is not None and tok != x:
            raise SyntaxError("expected %r got %r at %d in %s" % (x, tok, self.i, "".join(self.t)))
        self.i += 1
        return tok

    def expr(self):
        return self.orx()

    def orx(self):
        v = self.andx()
        while self.peek() == " or ":
            self.take(); v = float(bool(v) or bool(self.andx()))
        return v

    def andx(self):
        v = self.rel()
        while self.peek() == " and ":
            self.take(); v = float(bool(v) and bool(self.rel()))
        return v

    def rel(self):
        v = self.add()
        ops = {"=": lambda a, b: float(abs(a - b) < 1e-12), "≠": lambda a, b: float(a != b),
               "<": lambda a, b: float(a < b), ">": lambda a, b: float(a > b),
               "≤": lambda a, b: float(a <= b), "≥": lambda a, b: float(a >= b)}
        while self.peek() in ops:
            f = ops[self.take()]
            v = ew(f, v, self.add())
        return v

    def add(self):
        v = self.mul()
        while self.peek() in ("+", "-"):
            op = self.take(); r = self.mul()
            v = ew((lambda a, b: a + b) if op == "+" else (lambda a, b: a - b), v, r)
        return v

    def starts_atom(self, tok):
        return tok is not None and (tok in FUNCS or tok in ("(", "{", "π", "⁻") or tok.isdigit()
                                    or tok in (".", "ᴇ") or (len(tok) == 1 and tok.isupper())
                                    or tok == "θ" or tok.startswith("L"))

    def mul(self):
        v = self.ncr()
        while True:
            tok = self.peek()
            if tok in ("*", "/"):
                self.take(); r = self.ncr()
                v = ew((lambda a, b: a * b) if tok == "*" else (lambda a, b: a / b), v, r)
            elif self.starts_atom(tok) and tok != "⁻":
                v = ew(lambda a, b: a * b, v, self.ncr())  # implied multiplication
            else:
                return v

    def ncr(self):
        v = self.neg()
        while self.peek() == " nCr ":
            self.take(); k = self.neg()
            v = float(math.comb(int(v), int(k))) if 0 <= k <= v else 0.0
        return v

    def neg(self):
        if self.peek() == "⁻":
            self.take(); return ew(lambda a, b: -a, self.neg(), 0)
        return self.power()

    def power(self):
        v = self.post()
        while self.peek() == "^":
            self.take(); r = self.neg()
            v = ew(lambda a, b: a ** b, v, r)
        return v

    def post(self):
        v = self.atom()
        while self.peek() == "²":
            self.take(); v = ew(lambda a, b: a * a, v, 0)
        return v

    def number(self):
        s = ""
        while self.peek() is not None and (self.peek().isdigit() or self.peek() == "."):
            s += self.take()
        val = float(s) if s else 1.0
        if self.peek() == "ᴇ":
            self.take()
            sign = -1 if self.peek() == "⁻" and self.take() else 1
            e = ""
            while self.peek() is not None and self.peek().isdigit():
                e += self.take()
            val *= 10 ** (sign * int(e))
        return val

    def args(self):
        a = [self.expr()]
        while self.peek() == ",":
            self.take(); a.append(self.expr())
        if self.peek() == ")":
            self.take()
        return a

    def atom(self):
        tok = self.peek()
        if tok is None:
            raise SyntaxError("unexpected end")
        if tok.isdigit() or tok in (".", "ᴇ"):
            return self.number()
        if tok == "π":
            self.take(); return math.pi
        if tok == "(":
            self.take(); v = self.expr()
            if self.peek() == ")":
                self.take()
            return v
        if tok == "{":
            self.take(); a = [self.expr()]
            while self.peek() == ",":
                self.take(); a.append(self.expr())
            if self.peek() == "}":
                self.take()
            return a
        if tok in FUNCS:
            self.take(); return FUNCS[tok](*self.args())
        if tok.startswith("L") and len(tok) == 2:
            self.take(); L = self.env[tok]
            if self.peek() == "(":
                self.take(); idx = self.expr()
                if self.peek() == ")":
                    self.take()
                return L[int(idx) - 1]
            return list(L)
        if (len(tok) == 1 and tok.isupper()) or tok == "θ":
            self.take(); return self.env.get(tok, 0.0)
        raise SyntaxError("bad token %r in %s" % (tok, "".join(self.t)))


def lex_typed(s):
    """Turn what a user types (ASCII) into display tokens."""
    s = s.replace("-", "⁻") if s.startswith("-") else s
    out, i = [], 0
    names = sorted(list(FUNCS) + [" nCr "], key=len, reverse=True)
    while i < len(s):
        for n in names:
            if s.startswith(n, i):
                out.append(n); i += len(n); break
        else:
            c = s[i]
            if c == "-" and (not out or out[-1] in "(,{*/+-^"):
                c = "⁻"
            out.append(c); i += 1
    return out


def frac(v):
    if isinstance(v, list):
        return "{" + " ".join(frac(x) for x in v) + "}"
    f = Fraction(v).limit_denominator(9999)
    if abs(float(f) - v) < 1e-9 and f.denominator > 1:
        return "%d/%d" % (f.numerator, f.denominator)
    return num(v)


def num(v):
    if isinstance(v, list):
        return "{" + " ".join(num(x) for x in v) + "}"
    if abs(v - round(v)) < 1e-9 and (v == 0 or abs(v) >= 1e-6):
        return str(int(round(v)))
    return ("%.10g" % v)


# ---------- program runner ----------
def split_top(toks, sep=","):
    parts, cur, depth, instr = [], [], 0, False
    for t in toks:
        if t == '"':
            instr = not instr
        if not instr:
            if t in ("(", "{") or (t.endswith("(") and t != "("):
                depth += 1
            elif t in (")", "}"):
                depth -= 1
            elif t == sep and depth == 0:
                parts.append(cur); cur = []; continue
        cur.append(t)
    parts.append(cur)
    return parts


class Done(Exception):
    pass


def run(lines, inputs, max_steps=200000, stop_at_menu=True):
    env = {"L₁": [], "L₂": [], "L₃": []}
    out = []
    feed = list(inputs)
    labels = {}
    for n, l in enumerate(lines):
        if l and l[0] == "Lbl ":
            labels["".join(l[1:])] = n
    ev = lambda toks: Parser(toks, env).expr()
    stack = []
    pc, steps, menus = 0, 0, 0

    def skip_block(pc, stop_else):
        depth = 0
        while True:
            pc += 1
            l = lines[pc]
            h = l[0] if l else ""
            if h in ("For(", "While ", "Repeat ") or (h == "Then"):
                depth += 1
            elif h == "End":
                if depth == 0:
                    return pc
                depth -= 1
            elif h == "Else" and depth == 0 and stop_else:
                return pc

    while pc < len(lines):
        steps += 1
        if steps > max_steps:
            raise RuntimeError("too many steps (infinite loop?)")
        l = lines[pc]
        h = l[0] if l else ""
        nxt = pc + 1
        if h in ("", "Degree", "ClrHome", "Lbl ", "Pause "):
            pass
        elif h == "Stop":
            break
        elif h == "Goto ":
            stack = []; nxt = labels["".join(l[1:])]
        elif h == "Menu(":
            menus += 1
            if stop_at_menu and menus > 1 and "".join(l).startswith('Menu("ACT MATH 1/3'):
                break
            parts = split_top(l[1:])
            if parts[-1] and parts[-1][-1] == ")":
                parts[-1] = parts[-1][:-1]
            title = "".join(parts[0]).strip('"')
            opts = [("".join(parts[k]).strip('"'), "".join(parts[k + 1])) for k in range(1, len(parts), 2)]
            pick = int(feed.pop(0))
            out.append("[menu %s -> %s]" % (title, opts[pick - 1][0]))
            stack = []; nxt = labels[opts[pick - 1][1]]
        elif h == "Disp ":
            for p in split_top(l[1:]):
                if p and p[0] == '"':
                    out.append("".join(p).strip('"'))
                elif p and p[-1] == "►Frac":
                    out.append(frac(ev(p[:-1])))
                else:
                    out.append(num(ev(p)))
        elif h == "Input ":
            parts = split_top(l[1:])
            prompt = "".join(parts[0]).strip('"')
            var = "".join(parts[1])
            typed = feed.pop(0)
            out.append(prompt + typed)
            v = Parser(lex_typed(typed), env).expr()
            env[var] = v if isinstance(v, list) else float(v)
        elif h == "SortA(":
            name = l[1]; env[name] = sorted(env[name])
        elif h == "If ":
            c = ev(l[1:])
            then = lines[pc + 1] == ["Then"]
            if then:
                if c:
                    stack.append(("if",)); nxt = pc + 2
                else:
                    j = skip_block(pc + 1, True)
                    if lines[j] == ["Else"]:
                        stack.append(("if",))
                    nxt = j + 1
            elif not c:
                nxt = pc + 2
        elif h == "Else":
            nxt = skip_block(pc, False) + 1
            stack.pop()
        elif h == "For(":
            a = split_top(l[1:])
            if a[-1][-1] == ")":
                a[-1] = a[-1][:-1]
            var = a[0][0]
            env[var] = ev(a[1])
            end = ev(a[2])
            if env[var] > end:
                nxt = skip_block(pc, False) + 1
            else:
                stack.append(("for", pc, var, end))
        elif h == "Repeat ":
            stack.append(("repeat", pc))
        elif h == "End":
            top = stack[-1]
            if top[0] == "if":
                stack.pop()
            elif top[0] == "for":
                _, start, var, end = top
                env[var] += 1
                if env[var] <= end:
                    nxt = start + 1
                else:
                    stack.pop()
            elif top[0] == "repeat":
                if ev(lines[top[1]][1:]):
                    stack.pop()
                else:
                    nxt = top[1] + 1
        elif "→" in l:
            k = l.index("→")
            val = ev(l[:k])
            tgt = l[k + 1:]
            if tgt and tgt[0] == "dim(":
                env[tgt[1]] = [0.0] * int(val)
            elif tgt[0].startswith("L") and len(tgt) > 1:
                idx = int(Parser(tgt[2:], env).expr())
                env[tgt[0]][idx - 1] = val
            else:
                env[tgt[0]] = val
        else:
            raise SyntaxError("line %d not handled: %s" % (pc + 1, "".join(l)))
        pc = nxt
    return out


if __name__ == "__main__":
    lines = decode(sys.argv[1], sys.argv[2])
    print("\n".join(run(lines, sys.argv[3:])))
