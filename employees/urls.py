from django.urls import path
from . import views


urlpatterns = [    # Define employee-related URL patterns here
    path('<int:pk>/',views.employee_detail, name='employee_detail'),

]   