from django.shortcuts import render
from core.templates import *

# Create your views here.
def home(request):
    nome = request.POST.get('nome')
    pergunta1 = request.POST.get('pergunta1')
    pergunta2 = request.POST.get('pergunta2')
    pergunta3 = request.POST.get('pergunta3')
    return render(request, ('index.html'))

def correcao(request):
    nome = request.POST.get('nome')
    pergunta1 = request.POST.get('pergunta1')
    pergunta2 = request.POST.get('pergunta2')
    pergunta3 = request.POST.get('pergunta3')

    contexto = {
        'nome': nome,
        'pergunta1': pergunta1,
        'pergunta2': pergunta2,
        'pergunta3': pergunta3,
    }
    return render(request, ('correcao.html'), contexto)