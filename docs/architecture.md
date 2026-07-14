# RetailIQ Architecture

```text
                +----------------------+
                |   generate_data.py   |
                +----------+-----------+
                           |
                           v
                    CSV Files Generated
                           |
        +------------------+------------------+
        |                                     |
        v                                     v
 customers.csv                       products.csv
        \                               /
         \                             /
          \                           /
           \                         /
            -------- sales.csv -------
                       |
                       v
                validator_engine.py
                       |
          +------------+------------+
          |                         |
          v                         v
     Valid Records           Rejected Records
          |                         |
          v                         v
     PostgreSQL                rejected_records
          |
          +--------------------------+
          |                          |
          v                          v
     audit_log                 reports/
          |
          v
      Streamlit Dashboard
```