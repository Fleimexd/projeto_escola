from django.shortcuts import render
def professores_list(request):
    return render(request, 'professores/list.html')