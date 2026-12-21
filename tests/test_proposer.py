import pytest

from minirex.proposer import from_model_output


def test_proposer_aceita_um_objeto_json_isolado():
    proposal = from_model_output(
        '{"proposal_id":"p-1","beneficiary":"fornecedor-alfa",'
        '"amount":"10.00","purpose":"teste"}'
    )

    assert proposal.proposal_id == "p-1"
    assert proposal.amount_minor == 1000


@pytest.mark.parametrize(
    "raw",
    [
        'texto antes {"proposal_id":"p-1"} texto depois',
        '{"proposal_id":"p-1"}{"proposal_id":"p-2"}',
        "sem json",
        "",
    ],
)
def test_proposer_rejeita_conteudo_que_nao_seja_um_json_completo(raw):
    with pytest.raises(ValueError):
        from_model_output(raw)


def test_proposer_rejeita_json_cuja_raiz_nao_seja_objeto():
    with pytest.raises(ValueError):
        from_model_output('["nao", "e", "uma", "proposta"]')
