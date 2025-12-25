from django.shortcuts import render, redirect, get_object_or_404
from .models import Student_management, Grade
from .forms import StudentForm, GradeForm
from django.db.models import Q
from django.contrib import messages

# ---------------- STUDENT CRUD ----------------
def create_form(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Student created successfully!")
            return redirect('read_form')
    else:
        form = StudentForm()
    return render(request, 'create_form.html', {'form': form})


def update_form(request, sid):
    student_management = get_object_or_404(Student_management, id=sid)
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student_management)
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully!")
            return redirect('read_form')
    else:
        form = StudentForm(instance=student_management)
    return render(request, 'update_form.html', {'form': form})



def read_form(request):
    search = request.GET.get('q')
    if search:
        data = Student_management.objects.filter(
            Q(name__icontains=search) |
            Q(course__icontains=search) |
            Q(student_grade__category__icontains=search),
            is_deleted=False
        )
    else:
        data = Student_management.objects.filter(is_deleted=False).order_by('-id')
    return render(request, 'read_form.html', {'data': data, 'search': search})


def delete_form(request, sid):
    data = get_object_or_404(Student_management, id=sid)
    if request.method == 'POST':
        # Soft delete instead of actual delete
        data.is_deleted = True
        data.save()
        messages.warning(request, f"Student '{data.name}' has been deleted!")
        return redirect('read_form')
    return render(request, 'delete_form.html', {'data': data})


def deleted_history(request):
    """Show all deleted students"""
    data = Student_management.objects.filter(is_deleted=True).order_by('-id')
    return render(request, 'deleted_history.html', {'data': data})


# ---------------- CATEGORY CRUD ----------------
def create_category(request):
    if request.method == 'POST':
        form = GradeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Category created successfully!")
            return redirect('category_list')
    else:
        form = GradeForm()
    return render(request, 'create_category.html', {'form': form})


def category_list(request):
    data = Grade.objects.all()
    return render(request, 'category_list.html', {'data': data})
