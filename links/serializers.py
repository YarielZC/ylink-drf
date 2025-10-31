from rest_framework import serializers, status
from links.models import Link
 
class UserSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    username = serializers.CharField(read_only=True)

class LinkSerializer(serializers.ModelSerializer):
    
    owner = UserSerializer(read_only=True)

    class Meta:
        model = Link
        fields = '__all__'
        read_only_fields = [
            'owner',
            'count_touch',
            'short_url',
        ]

    # Validate if its a real url
    def validate_redirect_url(self, value):

        if value.find('https://') != -1 or value.find('http://') != -1:
            return value
        raise serializers.ValidationError(detail='Link need have: \'http://\' or \'https://\'',
                                          code=status.HTTP_400_BAD_REQUEST)