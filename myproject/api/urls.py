from django.urls import path
from base.views import ItemListView
from . import views


urlpatterns = [
    path('', views.getData),
    path('item/', views.addItem),
    path('items/', ItemListView.as_view(), name='item-list'),
]