from rest_framework import serializers
from .models import Project

class ProjectSerializer(serializers.ModelSerializer):
    contractor_name = serializers.CharField(source='contractor.get_full_name', read_only=True)
    
    class Meta:
        model = Project
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'overall_compliance', 'overall_progress')