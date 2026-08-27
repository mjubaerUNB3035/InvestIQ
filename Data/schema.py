```python
from Data.database import Database


def create_schema():
    """
    Create the initial database schema.
    """

    db = Database()
    connection = db.connect()

    with connection.cursor() as cursor:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS securities (
                symbol VARCHAR(20) PRIMARY KEY,
                company_name VARCHAR(255),
                exchange VARCHAR(50),
                currency VARCHAR(20),
                country VARCHAR(100),
                sector VARCHAR(100),
                industry VARCHAR(150),
                official_site VARCHAR(255),
                fiscal_year_end VARCHAR(30),
                latest_quarter DATE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
        )

    connection.commit()
    db.close()

    print("Securities table created successfully.")


if __name__ == "__main__":
    create_schema()
```
