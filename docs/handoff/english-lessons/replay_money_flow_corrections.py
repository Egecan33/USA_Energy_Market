from decimal import ROUND_HALF_EVEN, ROUND_HALF_UP
from decimal import Decimal as D

checks = 0


def check(label, value):
    global checks
    assert value, label
    checks += 1


check("correct quiz5 amount", (D(7500) * D(9000) / D(10500)).quantize(D(".01")) == D("6428.57"))
check("old printed-product error reproduced", D(7500) * D(".8571") == D("6428.25"))
check("credits conserve pool", (D(7500) + D(3000)) * D(9000) / D(10500) == D(9000))
check("negative target adds funding", D(9000) - D(-1500) == D(10500))
check("counterexample fully funds target", D(9000) - D(-1500) - D(10500) == 0)
check("unscoped expression underpays counterexample", D(10500) * D(9000) / D(10500) == D(9000))
rate = D(".874") * 45 * D("1.05") / D(".874") / 10
check("exact energy rate", rate == D("4.725"))
check("half-even energy display", rate.quantize(D(".01"), rounding=ROUND_HALF_EVEN) == D("4.72"))
check("half-up comparison", rate.quantize(D(".01"), rounding=ROUND_HALF_UP) == D("4.73"))
cap = D(110) * D("1.02") * D(".917") * D("329.17")
nits = D(115) * D("60050.97") / 365
check("unrounded subtotal", (cap + nits).quantize(D(".01")) == D("52787.61"))
check(
    "displayed subtotal difference",
    cap.quantize(D(".01")) + nits.quantize(D(".01")) == D("52787.62"),
)
for lf, expected in [(D(1), "12.73"), (D(".6"), "21.22")]:
    check(
        "FPR warning " + str(lf),
        (D(".9401") * 325 * 365 / (8760 * lf)).quantize(D(".01")) == D(expected),
    )
print("additional:", checks, "checks passed")
