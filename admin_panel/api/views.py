from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Item
from .serializers import ItemSerializer



@api_view(['POST'])
def add_items(request):
    item = ItemSerializer(data=request.data)
        
    if item.is_valid():
        item.save()
        print('saved')
        return Response(item.data)
    else:
        return Response(status=status.HTTP_404_NOT_FOUND)
      
@api_view(['GET'])
def get_items(request):
    items = Item.objects.all()
    serializer = ItemSerializer(items, many=True)
    print('all record')  
    return Response(serializer.data)

@api_view(['GET'])
def get_items_id(request, pk):
    items = Item.objects.get(pk=pk)
    serializer = ItemSerializer(items)
    print('one record')  
    return Response(serializer.data)

      