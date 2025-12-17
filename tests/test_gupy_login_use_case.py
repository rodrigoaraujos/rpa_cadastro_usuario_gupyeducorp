from  unittest.mock import Mock
from use_cases.gupy_login_use_case import executar_login_gupy

def test_executar_login_gupy():
    gupy_login_page = Mock()
    credentials = Mock()
    credentials.cpf="c"
    credentials.password="p"

    executar_login_gupy(gupy_login_page, credentials)

    gupy_login_page.acessar.assert_called_once()
    gupy_login_page.realizar_login.assert_called_once_with("c","p")