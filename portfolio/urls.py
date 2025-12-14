from django.urls import path
from . import views

urlpatterns = [
    path('', views.portfolio_home, name='home'),
    path('create/', views.create_portfolio, name='create_portfolio'),
    path('u/<str:username>/', views.public_portfolio, name='public_portfolio'),
    path('my-portfolio/', views.my_portfolio_view, name='my_portfolio'),
]
