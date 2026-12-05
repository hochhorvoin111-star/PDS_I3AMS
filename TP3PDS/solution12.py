"""

import pandas as pd
# import data.sales_utils as su

from pathlib import Path
import pandas as pd
import sales_utils as su

DATA = Path(__file__).resolve().parent

sales = su.load_sales(DATA / "sales.csv")
print(sales)

"""


"""
sales = su.load_sales("../data/sales.csv")
print(sales)

import pandas as pd
import sys

load_utils = sys.path.insert(1, "../data/sales_utils.py")


sales = load_utils.load_sales("../data/sales.csv")
print(sales)

"""


