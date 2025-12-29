from django.db import models


class Category(models.TextChoices):
    PRE_SERVICE = "PR", "Pre-Service Student"
    IN_SERVICE = "IN", "In-Service Student"
    STAFF = "ST", "Staff"
    ALL = "*", "All"


class Gender(models.TextChoices):
    MALE = "M", "Male"
    FEMALE = "F", "Female"
    ALL = "*", "All"


class Student(models.Model):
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

    def points(self):
        return (
            len(self.wins_first.all()) * 35
            + len(self.wins_second.all()) * 25
            + len(self.wins_third.all()) * 20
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


class EventRanking(models.Model):
    event = models.ForeignKey(
        "Event", on_delete=models.CASCADE, related_name="rankings"
    )

    category = models.CharField(
        max_length=2,
        choices=Category.choices,
        default=Category.ALL,
    )
    gender = models.CharField(
        max_length=1,
        choices=Gender.choices,
        default=Gender.ALL,
    )

    first = models.ForeignKey(
        "Student", on_delete=models.SET_NULL, null=True, related_name="wins_first"
    )
    second = models.ForeignKey(
        "Student", on_delete=models.SET_NULL, null=True, related_name="wins_second"
    )
    third = models.ForeignKey(
        "Student", on_delete=models.SET_NULL, null=True, related_name="wins_third"
    )

    class Meta:
        unique_together = ("event", "category", "gender")
        verbose_name = "Event Result"
        verbose_name_plural = "Event Results"

    def __str__(self):
        return f"{self.event.name} ({self.get_category_display().split(' ')[0]} - {self.get_gender_display()})"
