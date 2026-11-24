from rest_framework import viewsets
from rest_framework.response import Response

from .models import Document
from .serializers import DocumentSerializer
from .services import create_document_from_file


class DocumentViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer

    def create(self, request):
        document = create_document_from_file(request.FILES["file"])
        return Response(self.get_serializer(document).data, status=201)