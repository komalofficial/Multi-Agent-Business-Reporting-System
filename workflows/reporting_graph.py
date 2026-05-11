from langgraph.graph import StateGraph, END
from workflows.state import GraphState
from agents.planner import PlannerAgent
from agents.sql_agent import SQLAgent
from agents.analyst import AnalystAgent
from agents.writer import WriterAgent

def create_reporting_workflow():
    # Initialize agents
    planner = PlannerAgent()
    sql_agent = SQLAgent()
    analyst = AnalystAgent()
    writer = WriterAgent()
    
    # Initialize the graph
    workflow = StateGraph(GraphState)
    
    # Define Nodes
    workflow.add_node("planner", planner.plan_task)
    workflow.add_node("sql_agent", sql_agent.generate_and_execute)
    workflow.add_node("analyst", analyst.analyze_data)
    workflow.add_node("writer", writer.write_reports)
    
    # Define Edges (Sequential flow)
    workflow.set_entry_point("planner")
    workflow.add_edge("planner", "sql_agent")
    workflow.add_edge("sql_agent", "analyst")
    workflow.add_edge("analyst", "writer")
    workflow.add_edge("writer", END)
    
    # Compile
    return workflow.compile()

# Example usage (commented out)
# if __name__ == "__main__":
#     from dotenv import load_dotenv
#     load_dotenv()
#     app = create_reporting_workflow()
#     result = app.invoke({"task": "Generate a sales report for the last 3 months"})
#     print(result["report_paths"])
