from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm
from . models import Task
from django.contrib.auth.decorators import login_required

@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)
    return render(request, 'task_list.html',{'tasks': tasks})
@login_required
def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        due_date = request.POST.get('due_date')
        Task.objects.create(title=title, due_date=due_date, user=request.user)
        return redirect('task_list')
    return render(request, 'add_task.html')

def update_task(request, id):
    task = Task.objects.get(id=id)
    if request.method == "POST":
        task.title = request.POST.get('title')
        task.due_date = request.POST.get('due_date')
        task.completed = request.POST.get('completed') == 'on'
        task.save()
        return redirect('task_list')
    return render(request, 'update_task.html', {'task': task})

def delete_task(request, id):
    # pass
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('task_list')

def register(request):
    form = UserCreationForm()
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            print(form.errors)  
    return render(request, 'register.html', {'form': form})