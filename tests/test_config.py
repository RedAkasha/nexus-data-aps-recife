from aps_sintetico.config import carrega


def test_base_is_valid_scenario_name():
    assert carrega("base") == carrega()
