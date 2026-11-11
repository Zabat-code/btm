import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "game" / "python-packages"))

from btm_npc_bocas import EXPRESIONES, cobertura, seleccionar_variante


def test_only_active_speaker_and_exact_expression_use_variant():
    variants = {("mira", "neutral"): "mira_open_neutral"}
    assert seleccionar_variante("mira", "mira neutral", True, variants) == "mira_open_neutral"
    assert seleccionar_variante("dorian", "dorian neutral", True, variants) == "dorian neutral"
    assert seleccionar_variante("mira", "mira feliz", True, variants) == "mira feliz"
    assert seleccionar_variante("mira", "mira neutral", False, variants) == "mira neutral"


def test_coverage_does_not_infer_missing_expressions():
    result = cobertura(("mira",), {})
    assert tuple(result["mira"]) == EXPRESIONES
    assert not any(result["mira"].values())


if __name__ == "__main__":
    test_only_active_speaker_and_exact_expression_use_variant()
    test_coverage_does_not_infer_missing_expressions()
    print("2/2 OK")
