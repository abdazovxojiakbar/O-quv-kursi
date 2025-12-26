from django.shortcuts import render, redirect

from education.edu_models import Group
from education.forms.group import GroupForm


# All groups
def get_group(request):
    groups= Group.objects.all()
    group_count = Group.objects.count()
    context = {
        'groups':groups,
        'group_count':group_count
    }

    return render(request, 'group/list.html', context)


# Create group
def create_group(request):
    if request.method == "POST":

        form = GroupForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect("list-group")
    else:
        form = GroupForm(request.POST)

    return render(request, 'group/form.html', {'form': form})


# Detail group
def detail_group(request, pk):
    try:
        group = Group.objects.get(pk=pk)

    except Group.DoesNotExist:

        return render(request, "errors/404.html", status=404)

    return render(request, 'group/detail.html', {'group': group})


# Update group
def update_group(request, pk):
    try:
        group = Group.objects.get(pk=pk)
    except Group.DoesNotExist:
        return render(request, "errors/404.html", status=404)
    if request.method == "POST":
        form = GroupForm(request.POST,request.FILES,instance=group)
        if form.is_valid():
            form.save()
            return redirect("list-group")
    else:
        form = GroupForm(instance=group)
    return render(request, 'group/form.html', {'form': form})


# Delete group
def delete_group(request, pk):
    try:
        group = Group.objects.get(pk=pk)
    except Group.DoesNotExist:
        return render(request, "errors/404.html", status=404)
    if request.method == "POST":
        group.delete()
        return redirect("list-group")
    return render(request, 'group/delete.html', {'group': group})