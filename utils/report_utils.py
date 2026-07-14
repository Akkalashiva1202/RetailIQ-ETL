import pandas as pd
import os


def save_report(df, filename):

    os.makedirs("reports", exist_ok=True)

    path = os.path.join(
        "reports",
        filename
    )

    df.to_csv(
        path,
        index=False
    )

    return path