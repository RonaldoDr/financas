from rest_framework import serializers

from .models import MetaEconomia


class MetaEconomiaSerializer(serializers.ModelSerializer):
    class Meta:
        model = MetaEconomia
        fields = "__all__"

    def validate_valor_alvo(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "O valor alvo precisa ser maior que zero."
            )
        return value
