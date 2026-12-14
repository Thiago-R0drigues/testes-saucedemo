import pytest
from playwright.sync_api import expect

from conftest import fazer_login


def test_login_com_sucesso(page):
    fazer_login(page, "standard_user", "secret_sauce")

    expect(page.locator('[data-test="title"]')).to_have_text("Products")


@pytest.mark.parametrize(
    "usuario, senha, mensagem",
    [
        ("standard_user", "senha_errada", "do not match"),
        ("locked_out_user", "secret_sauce", "locked out"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
)
def test_login_com_erro(page, usuario, senha, mensagem):
    fazer_login(page, usuario, senha)

    expect(page.locator('[data-test="error"]')).to_contain_text(mensagem)
