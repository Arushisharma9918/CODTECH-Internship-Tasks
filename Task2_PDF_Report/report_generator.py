import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Table
from reportlab.lib.pagesizes import letter

data = pd.read_csv("data.csv")

table_data = [data.columns.tolist()] + data.values.tolist()

pdf = SimpleDocTemplate("student_report.pdf", pagesize=letter)

table = Table(table_data)

elements = []
elements.append(table)

pdf.build(elements)

print("PDF report generated successfully!")