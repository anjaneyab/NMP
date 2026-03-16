from rest_framework import serializers
from .models import Veg_Horti, Animal, Nursery, Gobbar

class VegHortiSerializer(serializers.ModelSerializer):
    class Meta:
        model = Veg_Horti
        fields = '__all__'


class AnimalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Animal
        fields = '__all__'


class NurserySerializer(serializers.ModelSerializer):
    class Meta:
        model = Nursery
        fields = '__all__'


class GobbarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gobbar
        fields = '__all__'
