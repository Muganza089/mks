from django.shortcuts import render

def home(request):
    return render(request, 'base.html', {
        'page': 'pages/core/home.html'
    })
def computerScience(request):
    return render(request, 'base.html', {
        'page': 'pages/core/informatique.html'
    })
def cctv(request):
    return render(request, 'base.html', {
        'page': 'pages/core/cctv.html'
    })

def welding_construction(request):
    return render(request, 'base.html', {
        'page': 'pages/core/soudure_construction.html'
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
