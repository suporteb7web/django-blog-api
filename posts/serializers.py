from rest_framework import serializers

from posts.validators import no_badword
from .models import Comment, Post, Category

class CategorySerializer(serializers.ModelSerializer):
    name = serializers.CharField(validators=[no_badword])
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']

class PostSerializer(serializers.ModelSerializer):
    title = serializers.CharField(validators=[no_badword])
    category = serializers.SlugRelatedField(
        queryset=Category.objects.all(),
        slug_field='slug',
        allow_null=True,
        required=False
    )

    class Meta:
        model = Post
        fields = [
            'id', 'title', 'author', 'content', 'created_at',
            'category'
        ]
        read_only_fields = ['id', 'author', 'created_at']
    
    def validate_title(self, value):
        if len(value) < 10:
            raise serializers.ValidationError("Title can't have less than 10 characters.")
        if value[0].isdigit():
            raise serializers.ValidationError("Title can't begin with numbers")
        return value
    
    def validate(self, data):
        content = data.get('content', '')
        category = data.get('category')

        if category and len(content) < 50:
            raise serializers.ValidationError({
                "content": "Posts with category can't have less than 50 characters"
            })
        return data

class CommentSerializer(serializers.ModelSerializer):
    content = serializers.CharField(validators=[no_badword])
    author_name = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'content', 'author_name', 'created_at']
        read_only_fields = ['id', 'author_name', 'created_at']