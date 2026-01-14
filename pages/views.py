from django.shortcuts import render

def home(request):
    return render(request, 'base.html', {
        'page': 'pages/core/home.html'
    })

def about(request):
    return render(request, 'base.html', {
        'page': 'pages/about.html'
    })

def services(request):
    return render(request, 'base.html', {
        'page': 'pages/services.html'
    })

def contact(request):
    return render(request, 'base.html', {
        'page': 'pages/contact.html'
    })
