import pytest


def fazer_login(page, usuario, senha):
    page.goto("/")
    page.locator('[data-test="username"]').fill(usuario)
    page.locator('[data-test="password"]').fill(senha)
    page.locator('[data-test="login-button"]').click()


@pytest.fixture
def pagina_logada(page):
    """Entrega a página já com o login feito."""
    fazer_login(page, "standard_user", "secret_sauce")
    return page
