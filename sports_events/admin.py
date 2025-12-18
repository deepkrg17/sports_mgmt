from django.contrib import admin

from .models import Event, Participation, Student


class ParticipationInline(admin.TabularInline):
    model = Participation
    fields = ["event"]
    extra = 4


class ParticipationAdmin(admin.ModelAdmin):
    list_display = ("event", "student", "result")
    list_filter = ("event", "student__gender", "student__category")
    search_fields = ("student__name", "event__name")
    ordering = ("event",)


class EventAdmin(admin.ModelAdmin):
    list_display = ("name", "time", "type")
    list_filter = ("type",)


class StudentAdmin(admin.ModelAdmin):
    list_display = ("name", "gender", "category", "roll")
    inlines = (ParticipationInline,)


admin.site.register(Student, StudentAdmin)
admin.site.register(Event, EventAdmin)
admin.site.register(Participation, ParticipationAdmin)
