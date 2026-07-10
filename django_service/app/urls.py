from django.urls import path

from .views import ItemDetail, ItemList

urlpatterns = [
    path("items/", ItemList.as_view(), name="item-list"),
    path("items/<int:pk>/", ItemDetail.as_view(), name="item-detail"),
]
