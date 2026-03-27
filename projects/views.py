from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Project
from .serializers import ProjectSerializer

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['status', 'health_status', 'contractor']
    search_fields = ['project_code', 'school_name']
    
    def get_queryset(self):
        user = self.request.user
        if user.is_dpw:
            return Project.objects.all()
        if user.is_contractor:
            return Project.objects.filter(contractor=user)
        return Project.objects.none()
    
    def get_serializer_class(self):
        return ProjectSerializer
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)