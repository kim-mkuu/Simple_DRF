from rest_framework.generics import ListAPIView
from base.models import Item
from api.serializer import ItemSerializer

class ItemListView(ListAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer


