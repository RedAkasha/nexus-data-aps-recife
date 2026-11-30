from aps_sintetico.ml_distrito import escolhe_modelo


def test_selecao_distrital_considera_linhas_de_base():
    cv = {
        "persistencia": (0.18, 0.01),
        "media_movel_3": (0.19, 0.01),
        "ridge": (0.24, 0.01),
        "arvore": (0.30, 0.02),
        "floresta": (0.28, 0.02),
    }

    escolhido, elegiveis = escolhe_modelo(cv)

    assert escolhido == "persistencia"
    assert elegiveis == ["persistencia", "media_movel_3"]
