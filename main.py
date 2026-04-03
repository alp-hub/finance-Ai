from fastapi import FastAPI, Request
from transformers import pipeline

app = FastAPI()
generator = pipeline("text-generation", model="gpt2")  # small & fast

#  Finance AI
@app.post("/finance")
async def finance_ai(request: Request):
    data = await request.json()
    prompt = f"Income: {data.get('income')}, Expenses: {data.get('expenses')}. Give savings & investment advice."
    result = generator(prompt, max_length=50)
    return {"module": "finance", "result": result[0]['generated_text']}

#  Payroll & Income AI
@app.post("/payroll")
async def payroll_ai(request: Request):
    data = await request.json()
    prompt = f"Salary: {data.get('salary')}, Bonuses: {data.get('bonus')}. Detect anomalies and subscription suggestions."
    result = generator(prompt, max_length=50)
    return {"module": "payroll", "result": result[0]['generated_text']}

#  Expense & Budget AI
@app.post("/expense")
async def expense_ai(request: Request):
    data = await request.json()
    prompt = f"Transactions: {data.get('transactions')}. Categorize, detect overspending, suggest budget."
    result = generator(prompt, max_length=50)
    return {"module": "expense", "result": result[0]['generated_text']}

#  Savings & Goal AI
@app.post("/savings")
async def savings_ai(request: Request):
    data = await request.json()
    prompt = f"Income: {data.get('income')}, Expenses: {data.get('expenses')}, Goals: {data.get('goals')}. Calculate optimal savings."
    result = generator(prompt, max_length=50)
    return {"module": "savings", "result": result[0]['generated_text']}

#  Investment AI
@app.post("/investment")
async def investment_ai(request: Request):
    data = await request.json()
    prompt = f"Savings: {data.get('savings')}, Risk: {data.get('risk')}. Suggest portfolio and risks."
    result = generator(prompt, max_length=50)
    return {"module": "investment", "result": result[0]['generated_text']}

#  Debt & Loan AI
@app.post("/debt")
async def debt_ai(request: Request):
    data = await request.json()
    prompt = f"Loans: {data.get('loans')}, Credit: {data.get('credit')}. Suggest repayment order & risk score."
    result = generator(prompt, max_length=50)
    return {"module": "debt", "result": result[0]['generated_text']}

#  Financial Health AI
@app.post("/financial_health")
async def health_ai(request: Request):
    data = await request.json()
    prompt = f"Salary: {data.get('salary')}, Expenses: {data.get('expenses')}, Savings: {data.get('savings')}, Debts: {data.get('debts')}. Compute financial health score."
    result = generator(prompt, max_length=50)
    return {"module": "financial_health", "result": result[0]['generated_text']}

#  Marketing AI
@app.post("/marketing")
async def marketing_ai(request: Request):
    data = await request.json()
    prompt = f"Product: {data.get('product')}, Audience: {data.get('audience')}. Generate posts and schedule."
    result = generator(prompt, max_length=50)
    return {"module": "marketing", "result": result[0]['generated_text']}

#  Task AI
@app.post("/tasks")
async def task_ai(request: Request):
    data = await request.json()
    prompt = f"Tasks: {data.get('tasks')}, Availability: {data.get('availability')}. Rank priority and delegation."
    result = generator(prompt, max_length=50)
    return {"module": "tasks", "result": result[0]['generated_text']}

#  Subscription & Anti-Fraud AI
@app.post("/subscription")
async def subscription_ai(request: Request):
    data = await request.json()
    prompt = f"Salary: {data.get('salary')}, Account activity: {data.get('activity')}. Suggest subscription tier and detect anomalies."
    result = generator(prompt, max_length=50)
    return {"module": "subscription", "result": result[0]['generated_text']}

#  Bug AI
@app.post("/bugs")
async def bug_ai(request: Request):
    data = await request.json()
    prompt = f"Bug reports: {data.get('bugs')}. Prioritize fixes and suggestions."
    result = generator(prompt, max_length=50)
    return {"module": "bugs", "result": result[0]['generated_text']}

#  Notification AI
@app.post("/notifications")
async def notification_ai(request: Request):
    data = await request.json()
    prompt = f"Events: {data.get('events')}. Draft messages, auto-replies, and track engagement."
    result = generator(prompt, max_length=50)
    return {"module": "notifications", "result": result[0]['generated_text']}

# Behavioral & Coaching AI
@app.post("/behavior")
async def behavior_ai(request: Request):
    data = await request.json()
    prompt = f"User behavior: {data.get('behavior')}. Send nudges and gamified rewards."
    result = generator(prompt, max_length=50)
    return {"module": "behavior", "result": result[0]['generated_text']}

#  Global Compliance & Analytics AI
@app.post("/compliance")
async def compliance_ai(request: Request):
    data = await request.json()
    prompt = f"Rules: {data.get('rules')}. Check compliance and generate analytics report."
    result = generator(prompt, max_length=50)
    return {"module": "compliance", "result": result[0]['generated_text']}

#  Cloud Optimization AI
@app.post("/optimization")
async def optimization_ai(request: Request):
    data = await request.json()
    prompt = f"System load: {data.get('load')}, Storage: {data.get('storage')}. Suggest optimizations."
    result = generator(prompt, max_length=50)
    return {"module": "optimization", "result": result[0]['generated_text']}
