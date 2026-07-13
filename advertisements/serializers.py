from django.contrib.auth.models import User
from rest_framework import serializers
from advertisements.models import Advertisement, AdvertisementStatusChoices


class UserSerializer(serializers.ModelSerializer):
    """Serializer для пользователя."""
    class Meta:
        model = User
        fields = ('id', 'username', 'first_name', 'last_name',)


class AdvertisementSerializer(serializers.ModelSerializer):
    """Serializer для объявления."""
    creator = UserSerializer(
        read_only=True,
    )

    class Meta:
        model = Advertisement
        fields = ('id', 'title', 'description', 'creator', 'status', 'created_at',)

    def create(self, validated_data):
        validated_data["creator"] = self.context["request"].user
        return super().create(validated_data)

    def validate(self, data):
        request = self.context.get('request')
        if not request or not request.user.is_authenticated:
            return data

        is_create = self.instance is None
        is_status_change_to_open = (
            self.instance is not None and
            self.instance.status != AdvertisementStatusChoices.OPEN and
            data.get('status') == AdvertisementStatusChoices.OPEN
        )

        if is_create or is_status_change_to_open:
            open_ads_count = Advertisement.objects.filter(
                creator=request.user,
                status=AdvertisementStatusChoices.OPEN
            ).count()

            if self.instance is not None and self.instance.status == AdvertisementStatusChoices.OPEN:
                open_ads_count -= 1

            if open_ads_count >= 10:
                raise serializers.ValidationError("Превышен лимит открытых объявлений (максимум 10).")

        return data