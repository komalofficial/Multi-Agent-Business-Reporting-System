from typing import TypedDict, List, Dict, Any, Annotated
import operator

class GraphState(TypedDict):
    task: str
    plan: Dict[str, Any]
    sql_queries: List[str]
    raw_data: Dict[str, Any]
    analysis: Dict[str, Any]
    insights: List[str]
    report_paths: Dict[str, str]
    errors: List[str]
