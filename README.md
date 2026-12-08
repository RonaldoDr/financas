# Finanças

Projeto desenvolvido com Django para organizar transações e metas de economia.

## Backend

O backend fica na pasta `backend/config`.

Para executar no Windows:

```bash
cd backend/config
py -m venv venv
venv\Scripts\activate
pip install -r ../requirements.txt
py manage.py migrate
py manage.py runserver
```

A API de metas fica em `/api/metas/`.

- **GET**: lista as metas cadastradas.
- **POST**: cadastra uma meta.
- O campo `valor_alvo` deve ser maior que zero.

Exemplo de dados para cadastrar:

```json
{
  "nome": "Viagem",
  "valor_alvo": "3000.00",
  "valor_guardado": "500.00",
  "data_limite": "2026-12-31"
}
```
