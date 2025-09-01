from django.shortcuts import render

def login(request):
    return render(request, 'portal/login.html')

def portal(request):
    return render(request, 'doc_app/doc.html')
