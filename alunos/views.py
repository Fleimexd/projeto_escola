from django.shortcuts import render

def alunos_list(request):
    return render(request, 'alunos/list.html')