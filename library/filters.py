import django_filters

from library.models import Book


class BookFilter(django_filters.FilterSet):

    publication_year_min = django_filters.NumberFilter(
        field_name='publication_year',
        lookup_expr='gte'
    )

    publication_year_max = django_filters.NumberFilter(
        field_name='publication_year',
        lookup_expr='lte'
    )

    class Meta:
        model = Book
        fields = ['author', 'publication_year_min', 'publication_year_max']