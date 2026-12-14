# Testes automatizados - SauceDemo

Projeto de estudo de automação de testes com **Python, Pytest e Playwright**,
usando o [SauceDemo](https://www.saucedemo.com), um site feito para treino.

## O que é testado

| Cenário | Resultado esperado |
|---|---|
| Login válido | Abre a lista de produtos |
| Senha errada | Mensagem de erro |
| Usuário bloqueado | Mensagem de erro |
| Usuário ou senha em branco | Campo obrigatório |
| Adicionar produto | Carrinho mostra 1 |
| Remover produto | Carrinho fica vazio |
| Finalizar compra | Mensagem de pedido concluído |

## Como rodar

```bash
pip install -r requirements.txt
playwright install chromium
pytest -v
```

Para ver o navegador funcionando: `pytest --headed --slowmo 500`
