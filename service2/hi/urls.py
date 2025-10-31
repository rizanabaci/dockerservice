from .views import CallService1View, UserListCreateView
from django.urls import path,include

urlpatterns = [
    path('call/',CallService1View.as_view(), name="call" ),
    path('login/',UserListCreateView.as_view(), name='user' )
]
