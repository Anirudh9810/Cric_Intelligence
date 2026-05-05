from typing import List
from logger_utils import log_event

def calculate_sum(values_list: List[float]) -> float:
    """Sums up a list of numbers."""
    log_event(f"calculate_sum called with: {values_list}")
    return sum(values_list)

def calculate_difference(value_a: float, value_b: float) -> float:
    """Calculates the difference between value_a and value_b."""
    log_event(f"calculate_difference called with: {value_a}, {value_b}")
    return value_a - value_b

def calculate_product(value_a: float, value_b: float) -> float:
    """Multiplies two values."""
    log_event(f"calculate_product called with: {value_a}, {value_b}")
    return value_a * value_b

def calculate_quotient(value_a: float, value_b: float) -> float:
    """Divides value A by value B."""
    log_event(f"calculate_quotient called with: {value_a}, {value_b}")
    if value_b == 0:
        log_event("calculate_quotient error: division by zero")
        raise ValueError("Cannot divide by zero")
    return value_a / value_b

def calculate_average(runs: int, innings_played: int, not_outs: int) -> float:
    """Computes cricket batting average."""
    log_event(f"calculate_average called with runs={runs}, innings={innings_played}, not_outs={not_outs}")
    dismissals = innings_played - not_outs
    if dismissals <= 0:
        return float('inf') # Infinite average if never dismissed
    return runs / dismissals
