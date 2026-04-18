from datetime import datetime, timedelta
from tabulate import tabulate

dars_jadvali = [
    ["Dushanba", "Matematika", "Fizika", "Kimyo"],
    ["Seshanba", "Ingliz tili", "Rus tili", "Biologiya"],
    ["Chorshanba", "Matematika", "Fizika", "Kimyo"],
    ["Payshanba", "Ingliz tili", "Rus tili", "Biologiya"],
    ["Juma", "Matematika", "Fizika", "Kimyo"],
]

print(tabulate(dars_jadvali, headers="firstrow", tablefmt="grid"))