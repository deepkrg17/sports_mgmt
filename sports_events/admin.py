from django.contrib import admin

from .models import Event, EventRanking, Participation, Student


class ParticipationInline(admin.TabularInline):
    model = Participation
    fields = ["event"]
    extra = 4


@admin.register(Participation)
class ParticipationAdmin(admin.ModelAdmin):
    list_display = ("event", "student", "result")
    list_filter = ("event", "student__gender", "student__category")
    search_fields = ("student__name", "event__name")
    ordering = ("event",)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("name", "time", "type")
    list_filter = ("type",)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("name", "gender", "category", "roll")
    inlines = (ParticipationInline,)
    search_fields = ("pk", "name", "roll")


@admin.register(EventRanking)
class EventRankingAdmin(admin.ModelAdmin):
    list_display = ("event", "category", "gender")
    autocomplete_fields = ("first", "second", "third")
