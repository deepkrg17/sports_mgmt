from django.db import models


class Student(models.Model):
    class Category(models.TextChoices):
        PRE_SERVICE = "PR", "Pre-Service Student"
        IN_SERVICE = "IN", "In-Service Student"
        STAFF = "ST", "Staff"

    class Gender(models.TextChoices):
        MALE = "M", "Male"
        FEMALE = "F", "Female"

    name = models.CharField(max_length=50)
    roll = models.IntegerField()

    category = models.CharField(
        max_length=2,
        choices=Category.choices,
    )

    gender = models.CharField(
        max_length=1,
        choices=Gender.choices,
    )

    def __str__(self):
        return f"{self.name.split(' ')[0]} ({self.category}-{self.roll})"


class Event(models.Model):
    class EventType(models.TextChoices):
        TRACK = "TR", "Track"
        FIELD = "FI", "Field"
        THROWING = "TH", "Throwing"
        RECREATIONAL = "RE", "Recreational"
        OTHER = "OT", "Other"

    name = models.CharField(max_length=50, unique=True)
    time = models.TimeField()

    type = models.CharField(
        max_length=2,
        choices=EventType.choices,
    )

    def __str__(self):
        return f"{self.name} ({self.get_type_display()})"


class Participation(models.Model):
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name="participations"
    )

    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="entries")

    result = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        unique_together = ("student", "event")
