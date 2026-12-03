import sqlite3

import pytest

from painel.extra import abre_banco


def test_formulario_guarda_status_e_valida_consistencia(tmp_path):
    con = abre_banco(tmp_path)
    raca = con.execute("SELECT id_raca_cor FROM raca_cor LIMIT 1").fetchone()[0]
    con.execute("INSERT INTO equipe VALUES ('eq-1', 'Equipe 1')")
    con.execute("INSERT INTO microarea VALUES (1, 1, 'eq-1')")

    con.execute(
        "INSERT INTO pessoa (id_raca_cor, deseja_informar_os, id_orientacao_sexual, "
        "deseja_informar_ig, id_identidade_genero, id_microarea, data_coleta) "
        "VALUES (?, 'Não', NULL, 'Não se aplica', NULL, 1, '2026-01-01')",
        (raca,),
    )
    assert con.execute(
        "SELECT deseja_informar_os, deseja_informar_ig FROM pessoa"
    ).fetchone() == ("Não", "Não se aplica")

    with pytest.raises(sqlite3.IntegrityError, match="Status de resposta"):
        con.execute(
            "INSERT INTO pessoa (id_raca_cor, deseja_informar_os, id_microarea, data_coleta) "
            "VALUES (?, 'Sim', 1, '2026-01-01')",
            (raca,),
        )
    con.close()
