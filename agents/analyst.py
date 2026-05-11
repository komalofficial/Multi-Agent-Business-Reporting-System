import json
import pandas as pd
import matplotlib.pyplot as plt
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from workflows.state import GraphState

class AnalystAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0)
        self.charts_dir = "charts"
        os.makedirs(self.charts_dir, exist_ok=True)

    def analyze_data(self, state: GraphState) -> GraphState:
        print("---ANALYST AGENT---")
        raw_data = state["raw_data"]
        plan = state["plan"]
        
        # Convert raw data back to dataframes for analysis
        dataframes = {{name: pd.DataFrame(data) for name, data in raw_data.items()}}
        
        # Generate Insights using LLM
        prompt = ChatPromptTemplate.from_template("""
        You are a Business Analyst. Analyze the following data summaries and provide key business insights.
        
        Data Summaries:
        {summaries}
        
        Task: {task}
        
        Provide a JSON response with:
        1. insights: A list of short, punchy business observations.
        2. kpi_summary: A dictionary of key metrics (e.g., Total Revenue, Growth %).
        """)
        
        summaries = {{name: df.describe().to_dict() for name, df in dataframes.items()}}
        chain = prompt | self.llm
        response = chain.invoke({{"summaries": json.dumps(summaries), "task": state["task"]}})
        
        content = response.content
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        
        analysis_result = json.loads(content)
        state["analysis"] = analysis_result.get("kpi_summary", {{}})
        state["insights"] = analysis_result.get("insights", [])
        
        # Generate Charts
        chart_paths = []
        for name, df in dataframes.items():
            if df.empty:
                continue
            
            # Simple heuristic for chart generation
            plt.figure(figsize=(10, 6))
            if 'sale_date' in df.columns and 'total_price' in df.columns:
                df['sale_date'] = pd.to_datetime(df['sale_date'])
                df.resample('M', on='sale_date')['total_price'].sum().plot(kind='line', marker='o')
                plt.title(f"Revenue Trend: {{name}}")
                plt.ylabel("Revenue")
            elif 'name' in df.columns and 'total_price' in df.columns:
                df.groupby('name')['total_price'].sum().sort_values(ascending=False).head(10).plot(kind='bar')
                plt.title(f"Top Performance: {{name}}")
                plt.ylabel("Total Sales")
            else:
                # Default bar chart for the first numeric column vs first string column
                numeric_cols = df.select_dtypes(include=['number']).columns
                string_cols = df.select_dtypes(include=['object']).columns
                if not numeric_cols.empty and not string_cols.empty:
                    df.groupby(string_cols[0])[numeric_cols[0]].sum().sort_values(ascending=False).head(10).plot(kind='bar')
                    plt.title(f"Performance: {{name}}")
            
            chart_path = os.path.join(self.charts_dir, f"{{name}}.png")
            plt.tight_layout()
            plt.savefig(chart_path)
            plt.close()
            chart_paths.append(chart_path)
        
        state["analysis"]["chart_paths"] = chart_paths
        return state
