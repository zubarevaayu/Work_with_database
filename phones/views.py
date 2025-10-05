from django.shortcuts import render, redirect

from phones.models import Phone

def index(request):
    return redirect('catalog')

def show_catalog(request):
    template = 'catalog.html'
    sort = request.GET.get('sort', '')
    all_phones = Phone.objects.all()


    if sort == 'name':
        result = all_phones.order_by("name")
        context = {'phones': result}
        return render(request, template, context)
    elif sort == 'min_price':
        result = all_phones.order_by("price")
        context = {'phones': result}
        return render(request, template, context)
    elif sort == 'max_price':
        result = all_phones.order_by("-price")
        context = {'phones': result}
        return render(request, template, context)

    context = {'phones': all_phones}
    return render(request, template, context)


def show_product(request, slug):
    template = 'product.html'
    phone = Phone.objects.get(slug=slug)
    context = {'phone': phone}
    return render(request, template, context)
