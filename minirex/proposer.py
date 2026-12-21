"""Faz o parsing da proposta recebida; não concede autorização."""
import json

from .domain import Proposal, parse_proposal


def from_model_output(text: str) -> Proposal:
    """Aceita somente um objeto JSON completo, sem texto adicional."""
    if not isinstance(text, str):
        raise TypeError("A saída do modelo deve ser texto.")

    try:
        raw = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError("A saída deve conter um único objeto JSON válido.") from exc

    if not isinstance(raw, dict):
        raise ValueError("A raiz da saída deve ser um objeto JSON.")

    return parse_proposal(raw)
