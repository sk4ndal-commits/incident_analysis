from rest_framework import serializers
from .models import Asset, Incident

class AssetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asset
        fields = '__all__'

class IncidentSerializer(serializers.ModelSerializer):
    asset_name = serializers.ReadOnlyField(source='asset.name')
    class Meta:
        model = Incident
        fields = '__all__'
