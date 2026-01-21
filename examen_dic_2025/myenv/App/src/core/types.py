from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Step:
    title: str
    text: str = ""
    latex: Optional[str] = None
    note: Optional[str] = None   # advertencias, aclaraciones

@dataclass
class SolutionTrace:
    steps: List[Step]
    result_latex: str
    result_text: str
