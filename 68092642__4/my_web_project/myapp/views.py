from unicodedata import name
from urllib import request

from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from myapp.models import Person
from django.db.models import Q

# หน้าแรก
def index(request):
    search_query = request.GET.get('q') 
    if search_query:
        all_person = Person.objects.filter(name__icontains=search_query)
    else:
        all_person = Person.objects.all()
    
    return render(request, 'index.html', {'all_person': all_person})

def about(request):
    return render(request, "about.html")

def form(request):
    if request.method == "POST":
        # รับข้อมูลจากฟอร์ม
        name = request.POST.get("name")
        age = request.POST.get("age")
        # บันทึกข้อมูลลงฐานข้อมูล
        person = Person.objects.create(
                    name=name,
                    age=age
                )
        # เปลี่ยนเส้นทางไปหน้าแรก
        return redirect("/")
    else:
        return render(request, "form.html")


# เพิ่มสองอันนี้
def edit(request, person_id): 
    person = get_object_or_404(Person, pk=person_id)
    
    if request.method == "POST":
        # รับค่าใหม่จาก input name="name" และ name="age" ใน HTML
        person.name = request.POST.get("name")
        person.age = request.POST.get("age")
        person.save() # บันทึกลง DB
        return redirect("/") # บันทึกเสร็จแล้วกลับหน้าแรก
        
    return render(request, "edit.html", {"person": person})

def delete(request, person_id):
    person = get_object_or_404(Person, pk=person_id)
    person.delete()
    return redirect("/")