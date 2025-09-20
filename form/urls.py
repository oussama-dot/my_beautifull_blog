from django.urls import path
from .views import posts , new_post , details , delete_post 
urlpatterns = [
    path('', posts , name="home"),
    path('add_post/', new_post , name= 'add_post'),
    path('details/<int:id>/' , details, name = "details" ),
    path("delete/<int:id>/",delete_post, name="delete_post"),

    
]