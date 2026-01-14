from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer
from drf_spectacular.utils import extend_schema

@extend_schema(tags=["Books"])
class BookListCreateAPIView(APIView):

    @extend_schema(
        summary="List all books",
        responses=BookSerializer(many=True)
    )
    def get(self, request):
        books = Book.objects.filter(is_active=True)
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Create a new book",
        request=BookSerializer,
        responses=BookSerializer
    )
    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
    


@extend_schema(tags=["Books"])
class BookDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Book.objects.get(pk=pk, is_active=True)
        except Book.DoesNotExist:
            return None

    @extend_schema(
        summary="Retrieve book by ID",
        responses=BookSerializer
    )
    def get(self, request, pk):
        book = self.get_object(pk)
        if not book:
            return Response(
                {"error": "Book not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = BookSerializer(book)
        return Response(serializer.data)

    @extend_schema(
        summary="Update book",
        request=BookSerializer,
        responses=BookSerializer
    )
    def put(self, request, pk):
        book = self.get_object(pk)
        if not book:
            return Response(
                {"error": "Book not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    @extend_schema(summary="Delete book")
    def delete(self, request, pk):
        book = self.get_object(pk)
        if not book:
            return Response(
                {"error": "Book not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        
        book.is_active = False
        book.save()
        return Response(
            {"message": "Book deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )
    


