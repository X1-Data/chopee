from django.urls import path
from .views import home, product_create, product_update, product_retrieve, product_delete, product_list

app_name = 'chopee'

urlpatterns = [
    path('', home, name='home'),
    path('product/', product_list, name='product_list'),
    path('create/', product_create, name='create'),
    path('retrieve/<int:pk>/', product_retrieve, name='retrieve'),
    path('update/<int:pk>/', product_update, name='update'),
    path('delete/<int:pk>/', product_delete, name='delete'),
]