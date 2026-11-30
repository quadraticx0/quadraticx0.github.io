#!/usr/bin/env python3
"""Build points.tsv, levels.tsv, not_isolated.tsv for Ozman-Siksek (OS19) from tables_raw.tsv
(output of extract.py), the explicit corrections below, and the Magma logs in checks/logs/.
Run from this directory:  python3 -I make_tsv.py
"""
import re
from fractions import Fraction

SOURCE = "OS19"
LEVELS = [34, 38, 42, 44, 45, 51, 52, 54, 55, 56, 63, 64, 72, 75, 81]
GENUS = {34: 3, 38: 4, 42: 5, 44: 4, 45: 3, 51: 5, 52: 5, 54: 4, 55: 5, 56: 5, 63: 5, 64: 3, 72: 5, 75: 5, 81: 4}
TABLE = {N: "Table 8.%d" % (i + 1) for i, N in enumerate(LEVELS)}   # arXiv v3 numbering (\numberwithin{table}{section})

# j-invariant corrections: (N, point) -> (corrected j as Magma-style expression in t, note)
J_CORR = {
    (75, "P_2"): ("-32768", "printed j = -12288000 (the CM -27 value, as in the X_0(63) table) corrected to -32768: "
                            "the j-map of X_0(75) evaluated at the printed coordinates gives -32768, which is the j "
                            "of the printed CM discriminant -11"),
    (75, "P_3"): ("-32768", "printed j = -12288000 corrected to -32768 (same reason as P_2)"),
}
# notes on misprinted coordinates (j, field and CM as printed are confirmed); filled from checks/logs
COORD_NOTES = {
    (38, "P_1"): "printed coordinates ((t+1)/2,0,(t-1)/2,1) are not on the printed (= recomputed) model; the only "
                 "closed point over Q(sqrt(-3)) with j=0 is (0,(-t-1)/2,-1,1) (j, field, CM as printed)",
    (38, "P_2"): "printed coordinates (0,(-t+1)/2,0,1) are not on the model; the only closed point over Q(sqrt(-3)) "
                 "with j=54000 is (0,0,(-t-1)/2,1) (j, field, CM as printed)",
    (38, "P_3"): "printed coordinates ((t+1)/3,(-t+1)/3,(t-1)/3,1) are not on the model; the only closed point over "
                 "Q(sqrt(-2)) with j=8000 is (0,-t/2,(-t-2)/2,1) (j, field, CM as printed); printed AL diagram "
                 "has w_2 and w_19 swapped (computed: w_2 fixes P, w_19 and w_38 map P to P^sigma)",
    (51, "P_2"): "printed first coordinate (-t+1)/9 should be (-t+5)/9 (j, field, CM as printed)",
    (75, "P_1"): "printed 4th coordinate (t-3)/2 should be (-t-3)/2 (j, field, CM as printed)",
    (81, "P_1"): "printed coordinates (-t/2,(t-1)/2,t/2,,1) should be (-t/2,(t-2)/2,t/2,1) (j, field, CM as printed)",
}


class QE:
    """a + b*t with t^2 = d, rational a, b."""
    d = None

    def __init__(self, a, b=0):
        self.a, self.b = Fraction(a), Fraction(b)

    @staticmethod
    def lift(x):
        return x if isinstance(x, QE) else QE(x)

    def __add__(self, o):
        o = QE.lift(o); return QE(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __neg__(self):
        return QE(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-QE.lift(o))

    def __rsub__(self, o):
        return QE.lift(o) - self

    def __mul__(self, o):
        o = QE.lift(o); return QE(self.a * o.a + QE.d * self.b * o.b, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = QE.lift(o)
        n = o.a * o.a - QE.d * o.b * o.b
        return self * QE(o.a / n, -o.b / n)

    def __rtruediv__(self, o):
        return QE.lift(o) / self


def evalj(expr, d):
    assert re.fullmatch(r"[0-9t+\-*/() ]+", expr), expr   # arithmetic only
    QE.d = d
    expr = re.sub(r"(\d+)", r"QE(\1)", expr)
    return QE.lift(eval(expr, {"QE": QE, "t": QE(0, 1)}))


def fr(x):
    return str(x.numerator) if x.denominator == 1 else "%d/%d" % (x.numerator, x.denominator)


# --- Magma logs -------------------------------------------------------------------------------
def read_logs():
    al, pt = {}, {}
    for N in LEVELS:
        for fn in ["checks/logs/check_%d.log" % N, "checks/logs/checkcorr_%d.log" % N]:
            try:
                txt = open(fn).read()
            except FileNotFoundError:
                continue
            for m in re.finditer(r"^AL N=(\d+) (P_\d+) w_(\d+) -> \[ (.*) \]$", txt, re.M):
                al.setdefault((int(m.group(1)), m.group(2)), {})[int(m.group(3))] = m.group(4)
            for m in re.finditer(r"^PT N=(\d+) (P_\d+) d=(-?\d+) (.*)$", txt, re.M):
                pt.setdefault((int(m.group(1)), m.group(2)), []).append((fn, m.group(4)))
    return al, pt


def main():
    rows = [l.rstrip("\n").split("\t") for l in open("tables_raw.tsv")][1:]
    al, pt = read_logs()
    out = []
    for r in rows:
        N, g, name, d = int(r[0]), int(r[1]), r[2], int(r[3])
        cm_printed, jexpr = r[6], r[9]
        assert g == GENUS[N]
        notes = []
        if (N, name) in J_CORR:
            jexpr, nt = J_CORR[(N, name)]
            notes.append(nt)
        j = evalj(jexpr, d)
        cm = cm_printed if cm_printed != "NO" else "no"
        if (N, name) in COORD_NOTES:
            notes.append(COORD_NOTES[(N, name)])
        if (N, name) in al:
            ws = sorted(w for w, tg in al[(N, name)].items() if tg.strip() == '%s^sigma' % name)
            fixed = sorted(w for w, tg in al[(N, name)].items() if tg.strip() == name)
            if ws:
                notes.append("w_d(P)=P^sigma for d in {%s} (pullback of a rational point on X_0(%d)/w_d)"
                             % (",".join(map(str, ws)), N))
            else:
                notes.append("no Atkin-Lehner involution maps P to P^sigma")
        out.append([SOURCE, N, g, name, d, fr(j.a), fr(j.b), cm, 1, TABLE[N] + " (arXiv v3)", "; ".join(notes)])
    for N in LEVELS:
        if not any(o[1] == N for o in out):
            out.append([SOURCE, N, GENUS[N], "-", "", "", "", "", 0, TABLE[N] + " (arXiv v3)",
                        "the table states: there are no non-cuspidal quadratic points on X_0(%d)" % N])
    out.sort(key=lambda o: (o[1], o[3] == "-", int(o[3][2:]) if o[3] != "-" else 0))
    with open("points.tsv", "w") as f:
        f.write("source\tN\tgenus\tpoint\td\ta\tb\tcm\tmultiplicity\tref\tnote\n")
        for o in out:
            f.write("\t".join(map(str, o)) + "\n")
    with open("not_isolated.tsv", "w") as f:
        f.write("source\tN\tgenus\tpoint\td\ta\tb\tcm\tmultiplicity\tref\tnote\twhy\n")
    with open("levels.tsv", "w") as f:
        f.write("source\tN\tgenus\tfinite\tfamilies\tn_isolated\treason\tref\n")
        for N in LEVELS:
            n = sum(o[8] for o in out if o[1] == N)
            reason = ("X_0(%d) is not hyperelliptic of genus %d and J_0(%d)(Q) is finite (Lemma 1.1), so X_0(%d)^(2)(Q) "
                      "injects into J_0(%d)(Q) and there are finitely many quadratic points; the tables list all "
                      "non-cuspidal ones (Main Theorem), hence all are isolated" % (N, GENUS[N], N, N, N))
            f.write("\t".join(map(str, [SOURCE, N, GENUS[N], "yes", "-", n, reason,
                                        "Lemma 1.1, Main Theorem (Sec. 1), %s (arXiv v3)" % TABLE[N]])) + "\n")
    print(len(out), "rows;", sum(o[8] for o in out), "closed points")


if __name__ == "__main__":
    main()
