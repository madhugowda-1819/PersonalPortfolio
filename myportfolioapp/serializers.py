from rest_framework import serializers
from .models import *

class CandidateSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(required=False)
    class Meta:
        model = Candidate
        fields = '__all__'

class AboutSerializer(serializers.ModelSerializer):
    class Meta:
        model = About
        fields = '__all__'

class ExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Experience
        fields = '__all__'

class QualificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Qualification
        fields = '__all__'

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'

class ProgrammingLanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProgrammingLanguage
        fields = '__all__'

class FrameworkAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = FrameworkAPI
        fields = '__all__'

class DatabaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Database
        fields = '__all__'

class ToolsPlatformsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ToolsPlatforms
        fields = '__all__'

class WebTechnologiesSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebTechnologies
        fields = '__all__'

class CoreConceptsSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoreConcepts
        fields = '__all__'

class OtherSkillsSerializer(serializers.ModelSerializer):
    class Meta:
        model = OtherSkills
        fields = '__all__'

class SocialMediaSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialMedia
        fields = '__all__'
