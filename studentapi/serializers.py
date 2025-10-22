
from rest_framework import serializers
from .models import StudentRegistration


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentRegistration
        fields = '__all__'