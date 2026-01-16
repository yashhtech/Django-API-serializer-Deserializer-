from rest_framework import serializers

class Stu_Serializer(serializers.Serializer):
    name = serializers.CharField()
    email = serializers.EmailField()
    city = serializers.CharField()

