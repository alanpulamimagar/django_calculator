from django.urls import path
from .views import calculator_view  # or whatever your main view function is called

urlpatterns = [
    path('', calculator_view, name='calculator'),
]
