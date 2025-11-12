from rest_framework import serializers
from property_app.models import PropertyModel

# Create your Serializers here.
class PropertySerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyModel
        fields = ['division', 'district', 'title', 'address']
        read_only_fields = ['user']