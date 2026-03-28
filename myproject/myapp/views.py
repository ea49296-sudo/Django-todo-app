from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from .forms import NewTaskForm

# Shows the to-do list stored in the session
def index(request):
    tasks = request.session.get('tasks', [])
    return render(request, 'myapp/index.html', {'tasks': tasks})

# Handles showing the form (GET) and processing it (POST)
def add(request):
    if request.method == 'POST':
        form = NewTaskForm(request.POST)
        if form.is_valid():
            task = form.cleaned_data['task']
            tasks = request.session.get('tasks', [])
            tasks.append(task)
            request.session['tasks'] = tasks
            return HttpResponseRedirect(reverse('myapp:index'))
    else:
        form = NewTaskForm()
    return render(request, 'myapp/add.html', {'form': form})

# Deletes a task by its position in the list
def delete(request, index):
    tasks = request.session.get('tasks', [])
    if 0 <= index < len(tasks):
        tasks.pop(index)
        request.session['tasks'] = tasks
    return HttpResponseRedirect(reverse('myapp:index'))