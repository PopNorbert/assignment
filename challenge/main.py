from webbrowser import Error

import tabula
import pathlib
import pandas as pd

def convert_to_csv():
    tabula.convert_into_by_batch("invoices", output_format='csv', pages='all')

def clean(x):
    if isinstance(x, str):
        x = x.replace("$", "")
    return float(x)

def validate_fields(invoices):
    for invoice in invoices:
        df = pd.read_csv(invoice)
        df.columns = ["Item","Quantity","Unit Price","Total"]

        df['Total'] = df['Total'].apply(clean)
        sum = df.iloc[:-1, 3].sum()

        if sum != df.iloc[-1,-1]:
            raise Error("Total doesnt match")


if __name__ == "__main__":
    convert_to_csv()
    invoices = pathlib.Path("C:\\Users\\norby\\Desktop\\assignment\\challenge\\invoices")
    inv = list(invoices.rglob("*.csv"))
    validate_fields(inv)