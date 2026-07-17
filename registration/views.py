from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Participant
from .forms import ParticipantForm

def home(request):
    return render(request, 'index.html')


def register(request):

    if request.method == "POST":

        form = ParticipantForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(request, "Participant Registered Successfully!")

            return redirect('participants')

    else:

        form = ParticipantForm()

    return render(request, 'register.html', {'form': form})


def participants(request):

    search = request.GET.get('search')

    if search:

        participants = Participant.objects.filter(name__icontains=search)

    else:

        participants = Participant.objects.all()

    return render(request, 'participants.html', {
        'participants': participants
    })


def update(request, id):

    participant = get_object_or_404(Participant, id=id)

    if request.method == "POST":

        form = ParticipantForm(request.POST, instance=participant)

        if form.is_valid():

            form.save()

            messages.success(request, "Participant Updated Successfully!")

            return redirect('participants')

    else:

        form = ParticipantForm(instance=participant)

    return render(request, 'update.html', {
        'form': form
    })


def delete(request, id):

    participant = get_object_or_404(Participant, id=id)

    if request.method == "POST":

        participant.delete()

        messages.success(request, "Participant Deleted Successfully!")

        return redirect('participants')

    return render(request, 'delete.html', {
        'participant': participant
    })