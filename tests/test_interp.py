"""The interpreter itself, against results that are known independently."""
import pytest

from ti.compiler import compile_source, to_tokens, token_names
from ti.interp import Machine, RunError, TIError, Unsupported, show


def value(text, **settings):
    return show(Machine({}, **settings).eval(token_names(to_tokens(text))))


def run(source, *inputs, **settings):
    return Machine({"TEST": compile_source("TEST", source).data}, list(inputs), **settings).run("TEST").lines


@pytest.mark.parametrize("text, wanted", [
    ("1/3", ".3333333333"), ("⁻2²", "-4"), ("2^3^2", "64"), ("6/2(3)", "9"), ("√(8", "2.828427125"),
    ("1ᴇ⁻4", "1E-4"), (".001", ".001"), ("12345678901", "1.23456789E10"), ("{1,2}+3", "{4 5}"),
    ("5 nCr 2", "10"), ("3!²", "36"), ("(1+2𝑖)(3-𝑖)", "5+5i"), ("sin(π)", "0"), ("cos(60°)", ".5"),
    ("[[1,2][3,4]]⁻¹", "[[-2 1][1.5 -.5]]"), ("det([[1,2][3,4]])", "-2"),
    ("*row(2,[[1,2][3,4]],2)", "[[1 2][6 8]]"), ("row+([[1,2][3,4]],1,2)", "[[1 2][4 6]]"),
    ("*row+(⁻3,[[1,2][3,4]],1,2)", "[[1 2][0 -2]]"), ("rowSwap([[1,2][3,4]],1,2)", "[[3 4][1 2]]"),
    ("rref([[1,2,3][2,4,7]])", "[[1 2 0][0 0 1]]"), ("fnInt(X²,X,0,3)", "9"),
    ("nDeriv(X³,X,2)", "12.000001"), ("seq(K²,K,1,4)", "{1 4 9 16}"), ('sub("ABC",2,1)', "B"),
    ("normalcdf(⁻1,1)", ".6826894921"), ("binomcdf(4,.5,2)", ".6875"), ("mean({1,2,4})", "2.333333333"),
    ("stdDev({2,4,4,4,5,5,7,9})", "2.138089935"), ("gcd(12,18)", "6"), ("round(2.345,2)", "2.35"),
    ("1=1.00000000001", "1"), ("1-1.00000000001=0", "0"), ("not(3)", "0"), ("1 or 0 and 0", "1"),
])
def test_values(text, wanted):
    assert value(text) == wanted


@pytest.mark.parametrize("text", ["sin⁻¹(.5)*90/sin⁻¹(1)", "tan⁻¹(1/√(3))*45/tan⁻¹(1)"])
@pytest.mark.parametrize("degree", [False, True])
def test_mode_independent_inverse(text, degree):
    assert value(text, degree=degree) == "30"


@pytest.mark.parametrize("text, error", [
    ("1/0", "DIVIDE BY 0"), ("√(⁻1)", "NONREAL ANS"), ("9ᴇ99*9", "OVERFLOW"), ("log(0)", "DOMAIN"),
    ('""+"A"', "INVALID DIM"), ("gcd(0,5)", "DOMAIN"), ("5⁻1", "SYNTAX"), ("{1,2}+{1,2,3}", "DIM MISMATCH"),
    ('1+"A"', "DATA TYPE"), ("[[1,2][2,4]]⁻¹", "SINGULAR MATRIX"), ("sin⁻¹(2)", "DOMAIN"),
])
def test_errors(text, error):
    with pytest.raises(TIError, match=error):
        value(text)


def test_unknown_token_is_never_guessed():
    with pytest.raises(Unsupported):
        value("toString(3)")


def test_control_flow():
    assert run("0→S\nFor(I,1,5)\nIf I=3\nThen\nS+10→S\nElse\nS+I→S\nEnd\nEnd\nDisp S") == ["22"]
    assert run("5→A\nWhile A>2\nA-1→A\nEnd\nRepeat A≥4\nA+1→A\nEnd\nDisp A") == ["4"]
    assert run('Lbl 1\nInput "A=",A\nIf A<0\nGoto 1\nDisp A', -1, 2) == ["A=-1", "A=2", "2"]


def test_frac_and_regression():
    assert run("Disp .125►Frac") == ["1/8"]
    assert run("Disp [[.5,2][1/3,⁻.25]]►Frac") == ["[[1/2 2][1/3 -1/4]]"]
    assert run("{1,2,3}→ʟPMX\n{3,5,7}→ʟPMY\nLinReg(ax+b) ʟPMX,ʟPMY\nDisp [a],[b],[r]") == ["2", "1", "1"]


def test_typed_function():
    assert run('Input "F(X)=",Str0\n4→X\nDisp expr(Str0)', "√(X)+abs(⁻X)")[-1] == "6"


def test_project_rules():
    with pytest.raises(RunError, match="more than 7 lines"):
        run("For(I,1,8)\nDisp I\nEnd")
    with pytest.raises(RunError, match="endless loop"):
        run("1→A\nWhile A\nEnd")
    with pytest.raises(RunError, match="never used"):
        run("Disp 1", 5)
