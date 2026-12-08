from datetime import date
from decimal import Decimal

from django.test import TestCase
from rest_framework.test import APIClient

from .models import MetaEconomia


class MetasAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = "/api/metas/"

    def test_get_lista_metas(self):
        MetaEconomia.objects.create(
            nome="Viagem",
            valor_alvo=Decimal("3000.00"),
            valor_guardado=Decimal("500.00"),
            data_limite=date(2026, 12, 31),
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_post_cria_meta(self):
        payload = {
            "nome": "Notebook",
            "valor_alvo": "4500.00",
            "valor_guardado": "0.00",
            "data_limite": "2027-06-30",
        }

        response = self.client.post(self.url, payload, format="json")

        self.assertEqual(response.status_code, 201)
        self.assertEqual(MetaEconomia.objects.count(), 1)

    def test_valor_alvo_zero_retorna_400(self):
        payload = {
            "nome": "Meta inválida",
            "valor_alvo": "0.00",
            "valor_guardado": "0.00",
            "data_limite": "2027-06-30",
        }

        response = self.client.post(self.url, payload, format="json")

        self.assertEqual(response.status_code, 400)
        self.assertIn("valor_alvo", response.data)
        self.assertEqual(
            str(response.data["valor_alvo"][0]),
            "O valor alvo precisa ser maior que zero.",
        )
