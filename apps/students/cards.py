from types import SimpleNamespace

from apps.academics.models import Enrollment
from apps.core.services import format_khmer_date, get_school_settings


class PreviewStudent:
    student_id = "STU-2026-0001"
    name_kh = "សុខ វិរៈ"
    name_en = "Sok Vireak"
    phone = "012 345 678"
    photo = None
    initials = "S"

    def get_gender_display(self):
        return "ប្រុស"


def active_enrollment(student):
    if not getattr(student, "pk", None):
        return None
    return (
        student.enrollments.filter(status=Enrollment.Status.ACTIVE)
        .select_related("course_class__course")
        .order_by("enrolled_on", "pk")
        .first()
    )


def preview_enrollment():
    course = SimpleNamespace(name="English", name_kh="")
    course_class = SimpleNamespace(name="Morning A", course=course)
    return SimpleNamespace(course_class=course_class)


def card_page_context(*, student, enrollment, back_url, is_preview=False, school=None, is_embed=False):
    school = school or get_school_settings()
    return {
        "page_title": "កាតសិស្ស" if is_preview else f"កាត {student.student_id}",
        "school": school,
        "student": student,
        "enrollment": enrollment,
        "card_start": format_khmer_date(school.card_start_date),
        "card_end": format_khmer_date(school.card_end_date),
        "back_url": back_url,
        "is_preview": is_preview,
        "is_embed": is_embed,
    }
