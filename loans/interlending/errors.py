"""Errors raised by inter-library lending."""


class InterlendingInputError(ValueError):
    """A field holds a value the record does not allow."""

    def __init__(self, field: str, problem: str) -> None:
        super().__init__(f"{field}: {problem}")
        self.field = field


class InterlendingRuleBroken(ValueError):
    """A business rule refuses the change; the rule is named by its constant."""

    def __init__(self, rule: str, problem: str) -> None:
        super().__init__(f"{rule}: {problem}")
        self.rule = rule


class InterlendingNotFound(LookupError):
    """No record has the id asked for."""

    def __init__(self, record: str, record_id: str) -> None:
        super().__init__(f"no {record} with id {record_id}")
        self.record = record
        self.record_id = record_id
