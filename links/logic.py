import random
import string
from links.models import Link
from rest_framework.exceptions import NotAcceptable
from rest_framework import status

# Create a id to reference a real url
def create_random_url(lenght: int) -> str:
    count = 0
    found = None
    while found or count <= 5:
        new_id = ''.join(random.choices(string.ascii_letters + string.digits, k=lenght))
        found = Link.objects.filter(short_url=new_id)
        count += 1
    
    if found:
        raise NotAcceptable('Internal Error', code=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return new_id