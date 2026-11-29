from rest_framework import serializers
from .models import Medicine


class MedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = [
            'id',
            'name',
            'manufacturer',
            'batch_number',
            'barcode',
            'manufacturing_date',
            'expiry_date',
            'quantity',
            'description',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']