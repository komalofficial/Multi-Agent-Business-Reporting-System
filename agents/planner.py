import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from workflows.state import GraphState

class PlannerAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0)

    def plan_task(self, state: GraphState) -> GraphState:
        print("---PLANNER AGENT---")
        task = state["task"]
        
        prompt = ChatPromptTemplate.from_template("""
        You are a Business Intelligence Planner. Your goal is to break down a business reporting request into a structured plan.
        
        Request: {task}
        
        Provide a JSON response with the following keys:
        1. kpis: List of key performance indicators to calculate.
        2. sql_objectives: List of data points needed from the database.
        3. chart_requirements: List of charts to generate (e.g., 'Revenue trend over time', 'Category performance').
        4. report_sections: List of sections for the final report.
        
        Ensure the plan is comprehensive but focused on the request.
        """)
        
        chain = prompt | self.llm
        response = chain.invoke({"task": task})
        
        # Extract JSON (handling potential markdown formatting)
        content = response.content
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        
        state["plan"] = json.loads(content)
        return state
