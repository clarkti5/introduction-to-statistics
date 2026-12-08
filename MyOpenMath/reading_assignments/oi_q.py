# Auto-numbering question builder: each method adds one answer part and returns its [ABn] placeholder.
from oi_reading_lib import write, _esc
class Q:
    def __init__(self): self.i = 0; self.ctl = ""; self.types = []; self.defs = set()
    def _n(self, t): k = self.i; self.i += 1; self.types.append(t); return k
    def define(self, name, arr):
        if name not in self.defs:
            self.ctl += f"${name} = array(" + ",".join(f'"{_esc(x)}"' for x in arr) + ")\n"; self.defs.add(name)
    def sel(self, arr, ans, name=None):
        k = self._n("choices")
        if name: self.define(name, arr); ref = f"${name}"
        else: ref = "array(" + ",".join(f'"{_esc(x)}"' for x in arr) + ")"
        self.ctl += f'$questions[{k}] = {ref}\n$displayformat[{k}] = "select"\n$noshuffle[{k}] = "all"\n$answer[{k}] = {ans}\n'
        return f"[AB{k}]"
    def mc(self, choices, ans, shuffle=True):
        k = self._n("choices")
        self.ctl += f"$questions[{k}] = array(" + ",".join(f'"{_esc(c)}"' for c in choices) + f")\n$answer[{k}] = {ans}\n" + ("" if shuffle else f'$noshuffle[{k}] = "all"\n')
        return f"[AB{k}]"
    def num(self, val, tol, show=None):
        k = self._n("number")
        self.ctl += f"$answer[{k}] = {val}\n$abstolerance[{k}] = {tol}\n" + (f'$showanswer[{k}] = "{_esc(show)}"\n' if show else "")
        return f"[AB{k}]"
    def exact(self, val):
        k = self._n("number"); self.ctl += f"$answer[{k}] = {val}\n"; return f"[AB{k}]"
    def rng(self, a, b, show):
        lo, hi = min(a, b), max(a, b)
        return self.num(round((lo+hi)/2, 6), round((hi-lo)/2 + 0.0001, 6), show)
    def calc(self, expr, show):
        k = self._n("calculated"); self.ctl += f'$answer[{k}] = "{expr}"\n$abstolerance[{k}] = 0.00005\n$showanswer[{k}] = "{_esc(show)}"\n'; return f"[AB{k}]"
    def raw(self, code): self.ctl += code
    # Chapter 5+ conventions
    SY = ["p","p̂","μ","x̄"]; RL = ["=","≠"]
    SY2 = ["p₁ − p₂","p̂₁ − p̂₂","μ₁ − μ₂","x̄₁ − x̄₂"]
    def _sy(self, two): return (self.SY2, "syms2") if two else (self.SY, "syms")
    def hyp(self, null, tol=0.0001, show=None, sym=0, two=False):
        arr, nm = self._sy(two)
        a = self.sel(arr, sym, nm); b = self.sel(self.RL, 0, "rels"); c = self.num(null, tol, show)
        d = self.sel(arr, sym, nm); e = self.sel(self.RL, 1, "rels"); f = self.num(null, tol, show)
        return f"<p>`H_0`: {a} {b} {c}</p>\n<p>`H_A`: {d} {e} {f}</p>"
    def pe(self, val, tol=0.0001, show=None, sym=1, two=False):
        arr, nm = self._sy(two)
        a = self.sel(arr, sym, nm); b = self.num(val, tol, show)
        return f"<p>Point estimate: {a} = {b}</p>"
    def ci(self, conf, subjects, lo, hi, tol=0.001, lo2=None, hi2=None):
        a = self.exact(conf); b = self.sel(subjects, 0, "subj")
        c = self.num(lo, tol) if lo2 is None else self.rng(lo, lo2, f"{lo}")
        d = self.num(hi, tol) if hi2 is None else self.rng(hi, hi2, f"{hi}")
        return f"<p>Interpretation: We are {a}% confident that {b} is between {c} and {d}.</p>"
    def write(self, S, fname, title, kind, about, qtext, sol, images=()):
        write(S, fname, title, kind, about, ",".join(self.types), self.ctl, qtext, sol, images=images)
