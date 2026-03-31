from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from datetime import date



def home_view(request):
    return render(request, 'home/page.html')



def bienvenida_view(request):
    contex = {
        "titulo_pagina" : "bienvenida",
        "hoy": date.today(),
    }
    return render(request, "bienvenida/page.html", contex)



def sobre_mi_view(request):
    contex = {
        "titulo_pagina" : "",
        "hoy": date.today(),
    }
    return render(request, "sobre_mi/page.html", contex)



def valores_view(request):
    contex = {
        "titulo_pagina" : "",
        "hoy": date.today(),
    }
    return render(request, "valores/page.html", contex)



def resumen_view(request):
    contex = {
        "titulo_pagina" : "",
        "hoy": date.today(),
    }
    return render(request, "resumen/page.html", contex)



def proyectos_view(request):
    contex = {
        "titulo_pagina" : "",
        "hoy": date.today(),
    }
    return render(request, "proyectos/page.html", contex)



def intereses_view(request):
    contex = {
        "titulo_pagina" : "",
        "hoy": date.today(),
    }
    return render(request, "intereses/page.html", contex)




def contacto_view(request):
    contex = {
        "titulo_pagina" : "",
        "hoy": date.today(),
    }
    return render(request, "contacto/page.html", contex)
