from django.shortcuts import render

from .models import Event, EventRanking, Student


def index(request):
    events = {}
    for t in Event.EventType:
        events[t.name] = Event.objects.filter(type=t.value)

    return render(request, "index.html", {"events": events})


def students(request):
    partcpts = Student.objects.all()
    return render(request, "students.html", {"partcpts": partcpts})


def event(request, id):
    context = {}
    evnt = Event.objects.get(pk=id)
    context["evnt_name"] = evnt.name
    entries = evnt.entries.all()

    if catg := request.GET.get("catg", ""):
        context["catg"] = catg
        entries = entries.filter(student__category=catg)
    if gender := request.GET.get("gender", ""):
        context["gender"] = gender
        entries = entries.filter(student__gender=gender)
    context["partcptns"] = entries

    return render(request, "tableview.html", context)


def results(request):
    rslts = EventRanking.objects.all().order_by("event", "-category", "-gender")
    return render(request, "results.html", {"rslts": rslts})
