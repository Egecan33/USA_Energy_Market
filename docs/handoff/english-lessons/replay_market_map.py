"""Replay all 97 original assertions with rational division, plus nine identities."""

import ast
from fractions import Fraction
from pathlib import Path


class Exact(ast.NodeTransformer):
    def visit_Constant(self, node):
        if isinstance(node.value, float):
            return ast.copy_location(
                ast.Call(
                    func=ast.Name(id="Fraction", ctx=ast.Load()),
                    args=[ast.Constant(str(node.value))],
                    keywords=[],
                ),
                node,
            )
        return node

    def visit_BinOp(self, node):
        node = self.generic_visit(node)
        if isinstance(node.op, ast.Div):
            return ast.copy_location(
                ast.Call(
                    func=ast.Name(id="exact_div", ctx=ast.Load()),
                    args=[node.left, node.right],
                    keywords=[],
                ),
                node,
            )
        return node


script = Path(__file__).with_name("replay_market_map_arithmetic.py").read_text()
scope = {"Fraction": Fraction, "exact_div": lambda a, b: Fraction(a) / Fraction(b)}
exec(
    compile(ast.fix_missing_locations(Exact().visit(ast.parse(script))), "<exact-replay>", "exec"),
    scope,
)
assert len(scope["results"]) == 97
share = 300 * Fraction(22300, 28000)
for rate, credit, charge in [
    (3500, Fraction(176875, 6), -Fraction(139375, 2)),
    (9337, Fraction(13211855, 168), -Fraction(10410755, 56)),
]:
    assert (340 - share) * rate * Fraction(5, 60) == credit
    assert -share * rate * Fraction(5, 60) == charge
    assert (340 - share) * (Fraction(rate) / 12) == credit
    assert -share * (Fraction(rate) / 12) == charge
assert (340 - share) * Fraction(5, 60) * 9337 == Fraction(1415 * 9337, 14 * 12)
print("PASS: 97 rational arithmetic checks and 9 exact interval/sign identities")
