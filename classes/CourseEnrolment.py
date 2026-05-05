from datetime import date


class CourseEnrolment:
    def __init__(
        self,
        id: int,
        course_name: str,
        start_date: date,
        end_date: date | None
    ):
        self.id = id
        self.course_name = course_name
        self.start_date = start_date
        self.end_date = end_date


class EnrolmentHistory:
    def __init__(self, enrolments: list[CourseEnrolment]):
        self.enrolments = enrolments

    @property
    def is_empty(self) -> bool:
        """
        Return True if there are no enrolments.
        Otherwise return False.
        """
        if len(self.enrolments):
            return False
        else:
            return True

    @property
    def active(self) -> list[CourseEnrolment]:
        """
        Return a list of enrolments that are currently active.

        An enrolment is active if end_date is None.
        """
        return [e for e in self.enrolments if e.end_date == None]

    @property
    def earliest(self) -> CourseEnrolment | None:
        """
        Return the enrolment with the earliest start_date.

        If there are no enrolments, return None.
        """
        if self.is_empty:
            return None
        else:
            min(self.enrolments, key=lambda e: e.start_date)

    @property
    def latest(self) -> CourseEnrolment | None:
        """
        Return the enrolment with the latest start_date.

        If there are no enrolments, return None.
        """
        if self.is_empty:
            return None
        else:
            max(self.enrolments, key=lambda e: e.start_date)

    def find_by_course_name(self, course_name: str) -> list[CourseEnrolment]:
        """
        Return all enrolments whose course_name matches the given course_name.

        Matching should be case-insensitive.
        """
        return [c for c in self.enrolments if c.course_name.lower() == course_name.lower()]

    def has_active_enrolment(self) -> bool:
        """
        Return True if at least one enrolment is active.
        Otherwise return False.
        """
        if len(self.active):
            return True
        else:
            return False
        

e1 = CourseEnrolment(
    id=1,
    course_name="Python Basics",
    start_date=date(2025, 1, 10),
    end_date=date(2025, 3, 10)
)

e2 = CourseEnrolment(
    id=2,
    course_name="Data Analysis",
    start_date=date(2025, 4, 1),
    end_date=None
)

e3 = CourseEnrolment(
    id=3,
    course_name="python basics",
    start_date=date(2024, 9, 1),
    end_date=date(2024, 12, 1)
)

history = EnrolmentHistory(enrolments=[e1, e2, e3])

