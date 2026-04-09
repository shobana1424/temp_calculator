from django.shortcuts import render

def converter(request):
    fahrenheit = None

    if request.method == "POST":
        celsius = request.POST.get('celsius')
        if celsius:
            fahrenheit = (float(celsius) * 9/5) + 32

    return render(request, 'converter.html', {
        'fahrenheit': fahrenheit
    })
