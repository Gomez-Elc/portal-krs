from urllib import response
from django.shortcuts import render
import os
from django.http import FileResponse

def inicio(request):
    return render(request, 'principal/home.html')

def sobre(request):
    return render(request, 'empresa/sobre.html')

def servicos(request):
    return render(request, 'servicos/servicos.html')

def contatos(request):
    return render(request, 'contatos/contatos.html')

def portifolio_download(request):
    raiz = os.path.dirname(os.path.dirname(__file__))
    portifolio_path = os.path.join(raiz, 'static', 'site', 'downloads', 'Apresentacao_KRS_APICE_Pt_v3.pdf')
    portifolio_pdf = os.path.basename(portifolio_path)

    response = FileResponse(open(portifolio_path, 'rb'), content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{portifolio_pdf}"'
    return response