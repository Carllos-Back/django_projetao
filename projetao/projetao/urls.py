from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render

# View simples para a home
def home(request):
    return render(request, 'home.html')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # Página principal
    path('personagens/', include('api_rick.urls')),  # App da API do Rick
]
