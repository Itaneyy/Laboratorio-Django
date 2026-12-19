from django.urls import path
from django.contrib.auth import views as auth_views
app_name = 'sistema'
urlpatterns = [
# rota principal passa a ser a tela de login
path('login/', auth_views.LoginView.as_view(template_name='sistema/login.html'), name='login'),
path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]