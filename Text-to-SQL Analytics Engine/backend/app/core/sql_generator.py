from typing import Dict, List
import google.generativeai as genai
from ..config import settings
import os
import yaml
import re

BASIC_TEMPLATES = {
    'orders_total': "SELECT id, customer_id, total_amount, order_date FROM orders ORDER BY order_date DESC LIMIT {limit}",
    'top_products': "SELECT p.id, p.name, SUM(oi.quantity) AS qty FROM order_items oi JOIN products p ON p.id=oi.product_id GROUP BY p.id, p.name ORDER BY qty DESC LIMIT {limit}",
    'payments': "SELECT * FROM payments ORDER BY payment_date DESC LIMIT {limit}",
}


def rule_based(nl: str, limit: int = 1000) -> str:
    q = nl.lower()
    # extract limit from the question (e.g. "top 5")
    match = re.search(r'(?:top|limit)\s+(\d+)', q)
    if match:
        extracted_limit = int(match.group(1))
        limit = extracted_limit

    if 'top' in q and 'product' in q:
        return BASIC_TEMPLATES['top_products'].format(limit=limit)
    if 'payment' in q:
        return BASIC_TEMPLATES['payments'].format(limit=limit)
    if 'order' in q or 'revenue' in q:
        return BASIC_TEMPLATES['orders_total'].format(limit=limit)
    return f"SELECT * FROM orders LIMIT {limit}"

class SQLGenerator:
    def __init__(self, provider: str = 'local'):
        self.provider = provider
        self.use_llm = False
        if settings.google_api_key:
            try:
                genai.configure(api_key=settings.google_api_key)
                self.model = genai.GenerativeModel('gemini-flash-latest')
                self.use_llm = True
                
                # Load schema and data dictionary for context
                base_path = os.path.dirname(os.path.dirname(__file__))
                with open(os.path.join(base_path, 'db', 'schema.sql'), 'r') as f:
                    self.schema = f.read()
                with open(os.path.join(base_path, 'db', 'data_dictionary.yml'), 'r') as f:
                    self.data_dict = f.read()
            except Exception as e:
                print(f"Error initializing Gemini: {e}")
                self.use_llm = False

    def generate(self, nl: str, examples: List[Dict], limit: int = 1000, previous_sql: str = None, error_msg: str = None) -> str:
        if not self.use_llm:
            return rule_based(nl, limit=limit)
        
        try:
            few_shot = ""
            if examples and not previous_sql:
                few_shot = "\nFew-shot examples:\n" + "\n".join([
                    f"Q: {e['metadata'].get('question', '')}\nSQL: {e['metadata'].get('sql', '')}" 
                    for e in examples if 'metadata' in e
                ])
            
            error_context = ""
            if previous_sql and error_msg:
                error_context = f"\nPREVIOUS QUERY FAILED:\nSQL: {previous_sql}\nError: {error_msg}\nPlease fix the SQL query to resolve this error."

            prompt = f"""
You are a Text-to-SQL expert. Generate a valid SQLite query for the following natural language question.

Database Schema:
{self.schema}

Data Dictionary (Synonyms & Formulas):
{self.data_dict}
{few_shot}

Question: {nl}
Constraint: Use a LIMIT of {limit} ONLY IF the question does not specify a different limit (e.g., "Top 5" should use LIMIT 5).{error_context}
Return ONLY the SQL query code, no markdown blocks, no explanations.
"""
            response = self.model.generate_content(prompt)
            sql = response.text.strip()
            if sql.startswith('```sql'):
                sql = sql.split('```sql')[1].split('```')[0].strip()
            elif sql.startswith('```'):
                sql = sql.split('```')[1].split('```')[0].strip()
            return sql
        except Exception as e:
            print(f"LLM Generation failed: {e}. Falling back to rule-based.")
            return rule_based(nl, limit=limit)

