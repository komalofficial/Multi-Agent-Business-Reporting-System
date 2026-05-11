import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from workflows.state import GraphState
from sqlalchemy import create_engine, text
import os
import pandas as pd

class SQLAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0)
        self.engine = create_engine(os.getenv("DATABASE_URL", "sqlite:///./reporting.db"))

    def generate_and_execute(self, state: GraphState) -> GraphState:
        print("---SQL AGENT---")
        plan = state["plan"]
        objectives = plan.get("sql_objectives", [])
        
        schema_info = """
        Table 'categories': id (int), name (varchar), description (text)
        Table 'products': id (int), name (varchar), price (float), category_id (int)
        Table 'customers': id (int), name (varchar), email (varchar), region_id (int)
        Table 'regions': id (int), name (varchar)
        Table 'sales': id (int), product_id (int), customer_id (int), quantity (int), total_price (float), sale_date (timestamp)
        """
        
        prompt = ChatPromptTemplate.from_template("""
        You are a SQL Expert. Generate SQLite queries to retrieve the data needed for these objectives:
        Objectives: {objectives}
        
        Database Schema:
        {schema}
        
        Provide a JSON response where each key is a descriptive name for the data and the value is the SQL query.
        Example: {{"revenue_by_month": "SELECT ...", "top_products": "SELECT ..."}}
        """)
        
        chain = prompt | self.llm
        response = chain.invoke({"objectives": objectives, "schema": schema_info})
        
        content = response.content
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        
        queries = json.loads(content)
        state["sql_queries"] = list(queries.values())
        
        raw_data = {}
        with self.engine.connect() as conn:
            for name, query in queries.items():
                print(f"Executing query: {name}")
                df = pd.read_sql(text(query), conn)
                raw_data[name] = df.to_dict(orient="records")
        
        state["raw_data"] = raw_data
        return state
