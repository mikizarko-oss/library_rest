from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response

from library.models import Author
from library.serializers import AuthorSerializer, BookSerializer


class AuthorViewSet(ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

    @action(detail=True, methods=['get'], url_path='books')
    def books(self, request, pk=None):
        author = self.get_object()
        books = author.books.select_related('author').all()

        serializer = BookSerializer(books, many=True)

        return Response(serializer.data)