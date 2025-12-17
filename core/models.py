from dataclasses import dataclass
from datetime import date
from typing import List, Optional

@dataclass
class Thesis:
    """
    A high-level macro view, e.g.
    "NZD will appreciate against USD because of the boom in international milk prices"
    """
    id: int
    description: str
    asset: str
    start_date: date


@dataclass
class Assumption:
    """
    A specific, testable belief that supports a thesis. Such as "milk price surges 
    strengthen the current account balance"
    """
    id: int
    thesis_id: int
    description: str
    category: str  # e.g. 'rates', 'growth', 'risk'
    is_core: bool  # core assumptions matter more for thesis health

@dataclass
class Measurement:
    """
    A measurable indicator used to evaluate an assumption.
    """
    id: int
    assumption_id: int
    name: str
    expected_behavior: str
    data_source: str  # e.g. 'manual', 'fred'
    review_frequency: str  # e.g. 'monthly', 'quarterly'

@dataclass
class Observation:
    """
    A recorded value for a measurement at a point in time.
    """
    id: int
    measurement_id: int
    observed_date: date
    value: float
    note: Optional[str] = None
