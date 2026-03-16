from rest_framework import serializers
from namma_app.models import CustomUser

class AndroidRegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = CustomUser
        fields = [
            "mobile_number",
            "first_name",
            "district",
            "taluku",
            "village"
        ]

    def create(self, validated_data):

        user = CustomUser(**validated_data)
        user.set_password(validated_data["first_name"])  # same as website logic
        user.save()

        return user
