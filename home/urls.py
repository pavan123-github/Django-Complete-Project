from django.urls import path
from .import views
from .views import TeachersView 

urlpatterns = [
    path('', views.index, name='index'),
    path('signup', views.signup, name='signup'),
    path('login', views.user_login, name="login"),
    path('logout', views.user_logout, name="logout"),
    path('teachers', TeachersView.as_view(), name='teachers' ),
    path('home_view', views.home_view, name='home_view')
]



