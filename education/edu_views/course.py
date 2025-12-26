from django.shortcuts import render, redirect

from education.edu_models import Course
from education.forms.course import CourseForm


#Barcha kurslar
def get_course(request):
    courses= Course.objects.all()
    course_count = Course.objects.count()
    context = {
        'courses':courses,
        'course_count':course_count
    }

    return render(request, 'course/list.html', context)


# Create course
def create_course(request):
    if request.method == "POST":

        form = CourseForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect("list-course")
    else:
        form = CourseForm(request.POST)

    return render(request, 'course/form.html', {'form': form})

# Detail course

def detail_course(request, pk):
    try:
        course = Course.objects.get(pk=pk)

    except Course.DoesNotExist:

        return render(request, "errors/404.html", status=404)

    return render(request, 'course/detail.html', {'course': course})

# Update course

def update_course(request, pk):
    try:
        course = Course.objects.get(pk=pk)
    except Course.DoesNotExist:
        return render(request, "errors/404.html", status=404)
    if request.method == "POST":
        form = CourseForm(request.POST,request.FILES,instance=course)
        if form.is_valid():
            form.save()
            return redirect("list-course")
    else:
        form = CourseForm(instance=course)
    return render(request, 'course/form.html', {'form': form})

# Delete course

def delete_course(request, pk):
    try:
        course = Course.objects.get(pk=pk)
    except Course.DoesNotExist:
        return render(request, "errors/404.html", status=404)
    if request.method == "POST":
        course.delete()
        return redirect("list-course")
    return render(request, 'course/delete.html', {'course': course})