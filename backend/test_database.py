
from app.database import table

try:
    response = table.meta.client.describe_table(
        TableName=table.name
    )

    print("Database connection successful!")
    print("Table Name:", response["Table"]["TableName"])
    print("Table Status:", response["Table"]["TableStatus"])

except Exception as e:
    print("Database connection failed:", e)
