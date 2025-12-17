from enum import Enum
from typing import List
from datetime import date

from core.models import Assumption, Measurement, Observation


class AssumptionStatus(Enum):
    HOLDING = "holding"
    STRAINING = "straining"
    BROKEN = "broken"
    UNCLEAR = "unclear"

def evaluate_correlation_measurement(
    correlation_value: float,
    upper_threshold: float,
    lower_threshold: float
) -> AssumptionStatus:
    """
    Evaluates the status of a correlation-based measurement.
    """
    if correlation_value >= upper_threshold:
        return AssumptionStatus.HOLDING

    if lower_threshold <= correlation_value < upper_threshold:
        return AssumptionStatus.STRAINING

    if correlation_value < lower_threshold:
        return AssumptionStatus.BROKEN

    return AssumptionStatus.UNCLEAR

def evaluate_assumption_status(
    measurement_statuses: List[AssumptionStatus],
    is_core: bool
) -> AssumptionStatus:
    """
    Determines assumption status based on its measurements.
    """
    if not measurement_statuses:
        return AssumptionStatus.UNCLEAR

    if AssumptionStatus.BROKEN in measurement_statuses:
        return AssumptionStatus.BROKEN

    if AssumptionStatus.STRAINING in measurement_statuses:
        return AssumptionStatus.STRAINING

    return AssumptionStatus.HOLDING
