# Interview Question: Course Enrolment History

You are given a simple system for tracking a student's course enrolments.

Each `CourseEnrolment` has:

- `id`: an integer identifier
- `course_name`: the name of the course
- `start_date`: the date the enrolment started
- `end_date`: the date the enrolment ended, or `None` if the enrolment is still active

An enrolment is considered **active** if:

```python
end_date is None
```
## Expected output
```text
False
[2]
3
2
[1, 3]
True
```


# Interview Question: Subscription Account History

You are given a simple system for tracking a customer's subscription history.

Each `Subscription` has:

- `id`: an integer identifier
- `plan_name`: the name of the subscription plan
- `monthly_price`: the monthly cost of the plan
- `start_date`: the date the subscription started
- `end_date`: the date the subscription ended, or `None` if the subscription is still active

A subscription is considered **active** if:

```python
end_date is None

```
## Expected output
```text
False
[3]
Premium
70.0
True
[2, 3]
2
```

