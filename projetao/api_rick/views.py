import requests
from django.shortcuts import render
from .decorators import group_required

@group_required('Grupo Rick')
def personagens(request):
    # URL da API
    url = "https://rickandmortyapi.com/api/character"

    # Consome a API
    response = requests.get(url)
    data = response.json()  # Converte para dicionário Python

    personagens = data['results']  # Lista de personagens

    # Passa os personagens para o template
    return render(request, 'personagens.html', {'personagens': personagens})
