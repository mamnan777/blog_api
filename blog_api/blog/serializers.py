from rest_framework import serializers

from .models import Comment, Post


class PostSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.username", read_only=True)

    class Meta:
        model = Post
        fields = (
            "id", "author", "title", "body",
            "created_at", "updated_at", "is_published",
        )
        read_only_fields = ("id", "created_at", "updated_at")


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.username", read_only=True)

    class Meta:
        model = Comment
        fields = (
            "id", "post", "author", "body",
            "created_at", "updated_at", "is_approved",
        )
        read_only_fields = ("id", "post", "created_at", "updated_at", "is_approved")