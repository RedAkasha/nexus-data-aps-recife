import pandas as pd
import pytest

from aps_sintetico.inferencia import pos_estratificada_idade


def test_pos_estratificacao_calcula_ep_por_faixa():
    v = pd.DataFrame({
        "idade_na_data_corte": [12, 13, 14, 16, 21, 22],
        "deseja_informar_os": ["1", "1", "0", "0", "1", "0"],
        "orientacao_sexual": ["154", "999", None, None, "154", None],
    })

    estimativa, ep = pos_estratificada_idade(v)

    assert estimativa == pytest.approx(2 / 3)
    assert ep == pytest.approx((1 / 18) ** 0.5)


def test_pos_estratificacao_exige_resposta_em_todas_as_faixas():
    v = pd.DataFrame({
        "idade_na_data_corte": [12, 20],
        "deseja_informar_os": ["1", "0"],
        "orientacao_sexual": ["154", None],
    })

    with pytest.raises(ValueError, match="respondentes em todas"):
        pos_estratificada_idade(v)
