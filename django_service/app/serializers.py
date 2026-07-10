from rest_framework import serializers
from .models import Item


class ItemSerializer(serializers.ModelSerializer):
    description = serializers.CharField(allow_blank=False, required=True)

    class Meta:
        model = Item
        fields = ["id", "name", "description"]
