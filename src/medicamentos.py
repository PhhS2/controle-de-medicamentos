import re

from src.database import DB_PATH, get_connection

_MAX_NOME = 100
_MAX_DOSE = 50
_REGEX_HORARIO = re.compile(r"^(?:[01]\d|2[0-3]):[0-5]\d$")

def _validar_id(med_id: int) -> None:
    if not isinstance(med_id, int) or isinstance(med_id, bool):
        raise TypeError("O ID deve ser um número inteiro.")
    if med_id < 1:
        raise ValueError("O ID deve ser maior que zero.")


def cadastrar_medicamento(
    nome: str, dose: str, horario: str, db_path: str = DB_PATH
) -> dict:
    nome, dose, horario = nome.strip(), dose.strip(), horario.strip()

    # Mensagens detalhadas para passar no teste e ajudar o usuário
    if not nome:
        raise ValueError("O nome do medicamento não pode ser vazio.")
    if not dose:
        raise ValueError("A dose não pode ser vazia.")
    if not horario:
        raise ValueError("O horário não pode ser vazio.")

    if len(nome) > _MAX_NOME:
        raise ValueError(f"O nome deve ter no máximo {_MAX_NOME} caracteres.")
    if len(dose) > _MAX_DOSE:
        raise ValueError(f"A dose deve ter no máximo {_MAX_DOSE} caracteres.")

    if not _REGEX_HORARIO.match(horario):
        raise ValueError("O horário deve estar no formato HH:MM (ex: 08:00, 22:30).")

    with get_connection(db_path) as conn:
        cursor = conn.execute(
            "INSERT INTO medicamentos (nome, dose, horario) VALUES (?, ?, ?)",
            (nome, dose, horario),
        )
        conn.commit()
        med_id = cursor.lastrowid

    return {"id": med_id, "nome": nome, "dose": dose, "horario": horario, "tomado": False}

def listar_medicamentos(db_path: str = DB_PATH) -> list[dict]:
    with get_connection(db_path) as conn:
        rows = conn.execute("SELECT * FROM medicamentos ORDER BY horario").fetchall()
    return [dict(row) for row in rows]

def marcar_como_tomado(med_id: int, db_path: str = DB_PATH) -> bool:
    _validar_id(med_id)
    with get_connection(db_path) as conn:
        cursor = conn.execute("UPDATE medicamentos SET tomado = 1 WHERE id = ?", (med_id,))
        conn.commit()
    return cursor.rowcount > 0

def remover_medicamento(med_id: int, db_path: str = DB_PATH) -> bool:
    _validar_id(med_id)
    with get_connection(db_path) as conn:
        cursor = conn.execute("DELETE FROM medicamentos WHERE id = ?", (med_id,))
        conn.commit()
    return cursor.rowcount > 0

def resetar_dia(db_path: str = DB_PATH) -> None:
    with get_connection(db_path) as conn:
        conn.execute("UPDATE medicamentos SET tomado = 0")
        conn.commit()
