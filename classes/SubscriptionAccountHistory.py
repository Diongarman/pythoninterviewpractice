from datetime import date


class Subscription:
    def __init__(
        self,
        id: int,
        plan_name: str,
        monthly_price: float,
        start_date: date,
        end_date: date | None
    ):
        self.id = id
        self.plan_name = plan_name
        self.monthly_price = monthly_price
        self.start_date = start_date
        self.end_date = end_date


class SubscriptionHistory:
    def __init__(self, subscriptions: list[Subscription]):
        self.subscriptions = subscriptions

    @property
    def is_empty(self) -> bool:
        """
        Return True if there are no subscriptions.
        Otherwise return False.
        """
        if len(self.subscriptions):
            return False
        else:
            return True

    @property
    def active(self) -> list[Subscription]:
        """
        Return a list of subscriptions that are currently active.

        A subscription is active if end_date is None.
        """
        return [s for s in self.subscriptions if (s.end_date is None)]

    @property
    def current_plan_name(self) -> str | None:
        """
        Return the plan_name of the active subscription.

        If there are no active subscriptions, return None.

        If there are multiple active subscriptions, return the one
        with the latest start_date.
        """
        if (self.is_empty):
            return None
        else:
            return max(self.active, key = lambda s: s.start_date).plan_name

    def total_spent(self) -> float:
        """
        Return the total amount spent across all completed subscriptions.

        Only count subscriptions where end_date is not None.

        For this exercise, assume:
        - each month has exactly 30 days
        - subscription duration in months is calculated as:
          (end_date - start_date).days / 30

        Example:
        A subscription costing 10.0 per month that lasts 60 days
        contributes 20.0 to total spent.
        """
        complete = [s for s in self.subscriptions if (s.end_date is not None)]

        return sum([(
            ((c.end_date - c.start_date).days / 30) * c.monthly_price)
            for c in complete
            ])

    def has_overlapping_subscriptions(self) -> bool:
        """
        Return True if any two subscriptions overlap in time.
        Otherwise return False.

        For this exercise:
        - A subscription with end_date=None should be treated as ongoing.
        - If one subscription ends on the same day another starts,
          that does not count as an overlap.

        Example of overlap:
        Subscription A: 2025-01-01 to 2025-03-01
        Subscription B: 2025-02-15 to 2025-04-01

        Example of no overlap:
        Subscription A: 2025-01-01 to 2025-03-01
        Subscription B: 2025-03-01 to 2025-05-01
        """
        for i in range(len(self.subscriptions)):
            for j in range(i+1, len(self.subscriptions)):
                if (self.is_overlap(self.subscriptions[i], self.subscriptions[j])):
                    return True
        return False
    
    def is_overlap(self, sub_a: Subscription, sub_b: Subscription):
        #if both subscriptions are ongoing - they have to overlap
        if (sub_a.end_date == None) and (sub_b.end_date == None):
            return True
        #if subscription A starts after B or Subscription B starts after A ends
        if (sub_a.start_date >= sub_b.end_date) or (sub_a.end_date <= sub_b.start_date):
            return False
        else:
            return True

    def find_by_plan_name(self, plan_name: str) -> list[Subscription]:
        """
        Return all subscriptions whose plan_name matches the given plan_name.

        Matching should be case-insensitive.
        """
        return [s for s in self.subscriptions if s.plan_name.lower() == plan_name.lower()]

    def most_expensive_completed_subscription(self) -> Subscription | None:
        """
        Return the completed subscription with the highest monthly_price.

        Only consider subscriptions where end_date is not None.

        If there are no completed subscriptions, return None.
        """
        complete = [s for s in self.subscriptions if s.end_date != None]
        if len(complete) == 0:
            return None
        
        return max(complete, key = lambda s: s.monthly_price)


# Example Test Data

s1 = Subscription(
    id=1,
    plan_name="Basic",
    monthly_price=10.0,
    start_date=date(2025, 1, 1),
    end_date=date(2025, 3, 2)
)

s2 = Subscription(
    id=2,
    plan_name="Premium",
    monthly_price=25.0,
    start_date=date(2025, 2, 15),
    end_date=date(2025, 4, 16)
)

s3 = Subscription(
    id=3,
    plan_name="Premium",
    monthly_price=30.0,
    start_date=date(2025, 5, 1),
    end_date=None
)

history = SubscriptionHistory(subscriptions=[s1, s2, s3])


# Tests

print(history.is_empty)
print([s.id for s in history.active])
print(history.current_plan_name)
print(history.total_spent())
print(history.has_overlapping_subscriptions())
print([s.id for s in history.find_by_plan_name("premium")])
print(history.most_expensive_completed_subscription().id)