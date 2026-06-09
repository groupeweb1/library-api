from rest_framework import serializers
from .models import Livre


class LivreSerializer(serializers.ModelSerializer):

    class Meta:
        model = Livre
        fields = "__all__"

    def validate_titre(self, value):
        if len(value) < 3:
            raise serializers.ValidationError(
                "Le titre doit contenir au moins 3 caractères."
            )
        return value

    def validate_isbn(self, value):
        if len(value) < 10:
            raise serializers.ValidationError(
                "ISBN invalide."
            )
        return value

    def validate(self, data):
        if data["titre"] == data["auteur"]:
            raise serializers.ValidationError(
                "Le titre et l'auteur ne peuvent pas être identiques."
            )
        return data