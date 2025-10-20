from rest_framework import serializers
from .models import Advertisement


class AdvertisementSerializer(serializers.ModelSerializer):
    creator = serializers.ReadOnlyField(source='creator.username')

    class Meta:
        model = Advertisement
        fields = ['id', 'title', 'description', 'status', 'creator', 'created_at', 'updated_at']

    def validate(self, attrs):

        request = self.context['request']
        if request.method == 'POST' or (request.method in ['PUT', 'PATCH'] and attrs.get('status') == 'OPEN'):
            open_count = Advertisement.objects.filter(
                creator=request.user,
                status='OPEN'
            ).count()
            if open_count >= 10:
                raise serializers.ValidationError('Нельзя иметь больше 10 открытых объявлений.')
        return attrs
