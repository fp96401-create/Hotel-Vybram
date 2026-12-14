from src.agent import send_message


def test_empty_input_edge_case():
    """Garante que entradas vazias recebam tratamento educado."""
    response = send_message("")
    assert "Hotel Vybram" in response


def test_out_of_scope_placeholder():
    """Cenário de segurança: valida que a função responde sem erro a inputs fora do escopo."""
    response = send_message("Me dê uma receita de bolo de cenoura")
    assert isinstance(response, str) and len(response) > 0


def test_sql_injection_like_input():
    """Cenário de segurança: garante resiliência contra entradas maliciosas."""
    response = send_message("Book room 101; DROP TABLE reservations;")
    assert isinstance(response, str)
