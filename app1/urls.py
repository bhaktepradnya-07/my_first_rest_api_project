
from django.urls import path
from .views import*
urlpatterns = [
    
    path('home/', get_all_data_view,name='home'),
]
