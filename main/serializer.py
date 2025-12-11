from rest_framework import serializers


from .models import Category,Movie
class CategorySerializer(serializers.ModelSerializer):
    # title = serializers.CharField()
    # slug = serializers.SlugField()
    # is_active = serializers.BooleanField()
    class Meta:
        model = Category
        fields = '__all__'
class MovieSerializer(serializers.ModelSerializer):
    # title = serializers.CharField()
    # slug = serializers.SlugField()
    # description = serializers.CharField()
    # poster = serializers.FileField()
    # star = serializers.IntegerField()
    # duration = serializers.TimeField()
    # is_active = serializers.BooleanField()
    class Meta:
        model = Movie
        fields = '__all__'

    

    
    
