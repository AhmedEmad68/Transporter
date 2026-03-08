from rest_framework import serializers
from .models import Trip, AddOn

class AddOnSerializer(serializers.ModelSerializer):
    class Meta:
        model = AddOn
        fields = "__all__"


class TripSerializer(serializers.ModelSerializer):
    addons = AddOnSerializer(many = True, read_only=True)

    class Meta:
        model = Trip
        fields = "__all__"