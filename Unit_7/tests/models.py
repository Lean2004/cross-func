"""
Model classes for Petstore API request/response bodies.

Instantiate these and pass the result to `to_json_dict(...)` as `requests`'
`json=` argument instead of building JSON by hand - see the
"Data Modeling Rule (No Raw JSON)" requirement.
"""
from dataclasses import dataclass, asdict
from typing import Optional, List


@dataclass
class Category:
    id: Optional[int] = None
    name: Optional[str] = None


@dataclass
class Tag:
    id: Optional[int] = None
    name: Optional[str] = None


@dataclass
class Pet:
    id: Optional[int] = None
    name: Optional[str] = None
    category: Optional[Category] = None
    photoUrls: Optional[List[str]] = None
    tags: Optional[List[Tag]] = None
    status: Optional[str] = None


def to_json_dict(model) -> dict:
    """Convert a dataclass model instance into a plain dict for requests' json= param."""
    return asdict(model)
