from rest_framework import serializers

from library.models import Author


class AuthorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Author

        fields = [
            'id',
            'first_name',
            'last_name',
            'birth_year',
        ]

        read_only_fields = ['id']

    def validate_birth_year(self, value):
        from django.utils import timezone

        current_year = timezone.now().year

        if value > current_year:
            raise serializers.ValidationError(
                'Godina rođenja ne može biti u budućnosti.'
            )

        return value