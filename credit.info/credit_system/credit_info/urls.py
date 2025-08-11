from django.urls import path
from . import views

urlpatterns = [
    path('get-credit-info/', views.get_credit_info, name='get_credit_info'),]
