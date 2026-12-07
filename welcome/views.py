from django.shortcuts import render


def home(request):
    return render(request, 'index.html')


def result(request):
    username = request.GET.get('username')
    form_data = request.GET.dict()

    return render(request, 'result.html', {
        'username': username,
        'form_data': form_data
    })