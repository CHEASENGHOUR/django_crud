from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
import os

# Create your views here.
def index(request):
    students = Student.objects.all()
    return render(request, "index.html", {"students": students})

def create(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        course = request.POST.get('course')
        image = request.FILES.get('image')
        Student.objects.create(name=name, email=email, age=age, course=course, image=image)
        return redirect("student_list")
    return render(request, "student_form.html")

def edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        old_image_path = None
        if student.image:
            old_image_path = student.image.path
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.age = request.POST['age']
        student.course = request.POST['course']
        if 'image' in request.FILES:
            student.image = request.FILES['image']

        if old_image_path and os.path.exists(old_image_path):
            try:
                os.remove(old_image_path)
                print(f"Deleted old image: {old_image_path}")
            except Exception as e:
                print(f"Error deleting old image: {e}")
        student.save()
        return redirect("student_list")
    return render(request, "student_form.html", {"student": student})

def delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    old_image_path = None
    if student.image:
        old_image_path = student.image.path
    if old_image_path and os.path.exists(old_image_path):
            try:
                os.remove(old_image_path)
                print(f"Deleted old image: {old_image_path}")
            except Exception as e:
                print(f"Error deleting old image: {e}")
    student.delete()
    return redirect("student_list")