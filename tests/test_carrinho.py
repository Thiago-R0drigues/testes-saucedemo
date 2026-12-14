from playwright.sync_api import expect


def adicionar_mochila(page):
    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()


def test_adicionar_produto(pagina_logada):
    adicionar_mochila(pagina_logada)

    expect(pagina_logada.locator('[data-test="shopping-cart-badge"]')).to_have_text("1")


def test_remover_produto(pagina_logada):
    adicionar_mochila(pagina_logada)
    pagina_logada.locator('[data-test="remove-sauce-labs-backpack"]').click()

    expect(pagina_logada.locator('[data-test="shopping-cart-badge"]')).to_have_count(0)


def test_finalizar_compra(pagina_logada):
    page = pagina_logada
    adicionar_mochila(page)
    page.locator('[data-test="shopping-cart-link"]').click()
    page.locator('[data-test="checkout"]').click()
    page.locator('[data-test="firstName"]').fill("Maria")
    page.locator('[data-test="lastName"]').fill("Silva")
    page.locator('[data-test="postalCode"]').fill("69000-000")
    page.locator('[data-test="continue"]').click()
    page.locator('[data-test="finish"]').click()

    expect(page.locator('[data-test="complete-header"]')).to_have_text(
        "Thank you for your order!"
    )
