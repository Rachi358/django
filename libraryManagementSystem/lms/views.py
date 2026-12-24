from django.shortcuts import render
from .models import Book


def home_page(request):
    return render(request, 'base.html')

def addbooks_page(request):
    return render(request, 'addbook.html')


def addingBook(request):
    if request.method == 'POST':
        bname = request.POST.get('banme')
        aname = request.POST.get('aname')
        price = float(request.POST.get('price'))
        copies = int(request.POST.get('copies'))

        Book.objects.create(bname=bname, aname=aname, price=price, copies=copies)
        return render(request, 'base.html', context={'msg' : 'Book Added'})
    else:
        return render(request, 'base.html', context={'msg' : 'Something went wrong.'})

def listbook(request):
    qs = Book.objects.all()
    return render(request, 'booklist.html', context={'qs':qs})

def deletebook(request,id):
    Book.objects.get(id=id).delete()
    return render(request, 'base.html', context={'msg' : 'Book is no longer exits.'})

def editbook(request,id):
    b = Book.objects.get(id = id)
    return render(request, 'editsbooks.html', context={'b':b})

def updatebook(request):
    if request.method == 'POST':
        bname = request.POST.get('banme')
        aname = request.POST.get('aname')
        price = float(request.POST.get('price'))
        copies = int(request.POST.get('copies'))

        Book.objects.update(bname=bname, aname=aname, price=price, copies=copies)
        return render(request, 'base.html', context={'msg':'Book updated successfuly.'})
