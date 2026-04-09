import os
import tempfile

import pytest

from src.database import inicializar_banco
from src.medicamentos import (
    cadastrar_medicamento,
    listar_medicamentos,
    marcar_como_tomado,
    remover_medicamento,
    resetar_dia,
)


@pytest.fixture
def db_temp():
    with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
        db_path = f.name
    inicializar_banco(db_path)
    yield db_path
    os.unlink(db_path)


# ---------- Caminho feliz ----------

def test_cadastrar_medicamento_com_sucesso(db_temp):
    med = cadastrar_medicamento("Losartana", "1 comprimido", "08:00", db_path=db_temp)
    assert med["nome"] == "Losartana"
    assert med["dose"] == "1 comprimido"
    assert med["horario"] == "08:00"
    assert med["tomado"] is False
    assert med["id"] is not None


def test_listar_retorna_medicamentos_cadastrados(db_temp):
    cadastrar_medicamento("Metformina", "500mg", "07:00", db_path=db_temp)
    cadastrar_medicamento("Atenolol", "25mg", "12:00", db_path=db_temp)
    meds = listar_medicamentos(db_path=db_temp)
    assert len(meds) == 2
    nomes = [m["nome"] for m in meds]
    assert "Metformina" in nomes
    assert "Atenolol" in nomes


def test_marcar_como_tomado(db_temp):
    med = cadastrar_medicamento("Rivotril", "0,5mg", "22:00", db_path=db_temp)
    resultado = marcar_como_tomado(med["id"], db_path=db_temp)
    assert resultado is True
    meds = listar_medicamentos(db_path=db_temp)
    assert meds[0]["tomado"] == 1


def test_remover_medicamento_existente(db_temp):
    med = cadastrar_medicamento("Omeprazol", "20mg", "07:30", db_path=db_temp)
    resultado = remover_medicamento(med["id"], db_path=db_temp)
    assert resultado is True
    meds = listar_medicamentos(db_path=db_temp)
    assert len(meds) == 0


def test_resetar_dia_desmarca_todos(db_temp):
    med1 = cadastrar_medicamento("Vitamina D", "1 capsula", "08:00", db_path=db_temp)
    med2 = cadastrar_medicamento("Magnesio", "400mg", "20:00", db_path=db_temp)
    marcar_como_tomado(med1["id"], db_path=db_temp)
    marcar_como_tomado(med2["id"], db_path=db_temp)
    resetar_dia(db_path=db_temp)
    meds = listar_medicamentos(db_path=db_temp)
    assert all(m["tomado"] == 0 for m in meds)


def test_listar_ordenado_por_horario(db_temp):
    cadastrar_medicamento("Noturno", "1cp", "22:00", db_path=db_temp)
    cadastrar_medicamento("Matinal", "1cp", "07:00", db_path=db_temp)
    cadastrar_medicamento("Almoco", "1cp", "12:00", db_path=db_temp)
    meds = listar_medicamentos(db_path=db_temp)
    horarios = [m["horario"] for m in meds]
    assert horarios == sorted(horarios)


# TESTE DE ENTRADA INVÁLIDA

def test_cadastrar_nome_vazio_levanta_erro(db_temp):
    with pytest.raises(ValueError, match="nome"):
        cadastrar_medicamento("", "1 comprimido", "08:00", db_path=db_temp)


def test_cadastrar_dose_vazia_levanta_erro(db_temp):
    with pytest.raises(ValueError, match="dose"):
        cadastrar_medicamento("Losartana", "", "08:00", db_path=db_temp)


def test_cadastrar_horario_vazio_levanta_erro(db_temp):
    with pytest.raises(ValueError, match="hor"):
        cadastrar_medicamento("Losartana", "1 comprimido", "", db_path=db_temp)


def test_cadastrar_horario_formato_invalido(db_temp):
    with pytest.raises(ValueError, match="HH:MM"):
        cadastrar_medicamento("Losartana", "50mg", "8h", db_path=db_temp)


def test_cadastrar_horario_hora_impossivel(db_temp):
    with pytest.raises(ValueError, match="HH:MM"):
        cadastrar_medicamento("Losartana", "50mg", "25:00", db_path=db_temp)


def test_cadastrar_horario_minuto_impossivel(db_temp):
    with pytest.raises(ValueError, match="HH:MM"):
        cadastrar_medicamento("Losartana", "50mg", "08:99", db_path=db_temp)


def test_cadastrar_nome_muito_longo_levanta_erro(db_temp):
    with pytest.raises(ValueError, match="100"):
        cadastrar_medicamento("A" * 101, "50mg", "08:00", db_path=db_temp)


def test_cadastrar_dose_muito_longa_levanta_erro(db_temp):
    with pytest.raises(ValueError, match="50"):
        cadastrar_medicamento("Losartana", "B" * 51, "08:00", db_path=db_temp)


# ---------- SQL Injection ----------

def test_sql_injection_no_nome_nao_quebra_banco(db_temp):
    nome_malicioso = "'; DROP TABLE medicamentos; --"
    med = cadastrar_medicamento(nome_malicioso, "50mg", "08:00", db_path=db_temp)
    assert med["nome"] == nome_malicioso
    meds = listar_medicamentos(db_path=db_temp)
    assert len(meds) == 1


def test_sql_injection_na_dose_nao_quebra_banco(db_temp):
    dose_maliciosa = "1mg' OR '1'='1"
    med = cadastrar_medicamento("Losartana", dose_maliciosa, "08:00", db_path=db_temp)
    assert med["dose"] == dose_maliciosa
    meds = listar_medicamentos(db_path=db_temp)
    assert len(meds) == 1


# ---------- Casos limite ----------

def test_remover_medicamento_inexistente_retorna_false(db_temp):
    assert remover_medicamento(9999, db_path=db_temp) is False


def test_marcar_tomado_id_inexistente_retorna_false(db_temp):
    assert marcar_como_tomado(9999, db_path=db_temp) is False


def test_listar_banco_vazio_retorna_lista_vazia(db_temp):
    assert listar_medicamentos(db_path=db_temp) == []


def test_cadastrar_medicamento_com_espacos_extras(db_temp):
    med = cadastrar_medicamento("  Losartana  ", "  50mg  ", "  08:00  ", db_path=db_temp)
    assert med["nome"] == "Losartana"
    assert med["dose"] == "50mg"
    assert med["horario"] == "08:00"


def test_id_zero_levanta_erro(db_temp):
    with pytest.raises(ValueError):
        remover_medicamento(0, db_path=db_temp)


def test_id_negativo_levanta_erro(db_temp):
    with pytest.raises(ValueError):
        marcar_como_tomado(-1, db_path=db_temp)
