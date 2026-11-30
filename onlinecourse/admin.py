"""Django admin configuration for the online course application."""

from django.contrib import admin

from .models import (
    Course,
    Lesson,
    Instructor,
    Learner,
    Question,
    Choice,
    Submission,
)


class ChoiceInline(admin.TabularInline):
    """Manage answer choices on the question administration page."""
    model = Choice
    extra = 4


class QuestionInline(admin.StackedInline):
    """Manage exam questions on the lesson administration page."""
    model = Question
    extra = 2


class LessonInline(admin.StackedInline):
    """Manage lessons on the course administration page."""
    model = Lesson
    extra = 1


class CourseAdmin(admin.ModelAdmin):
    """Configure course administration."""
    inlines = [LessonInline]
    list_display = ("name", "pub_date", "total_enrollment")
    list_filter = ("pub_date",)
    search_fields = ("name", "description")


class LessonAdmin(admin.ModelAdmin):
    """Configure lesson administration and associated exam questions."""
    inlines = [QuestionInline]
    list_display = ("title", "course", "order")


class QuestionAdmin(admin.ModelAdmin):
    """Configure question administration and answer choices."""
    inlines = [ChoiceInline]
    list_display = ("question_text", "lesson", "grade")


admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Instructor)
admin.site.register(Learner)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Submission)
