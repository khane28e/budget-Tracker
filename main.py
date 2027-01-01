import pandas as pandas

categories = ["acc", "budgets", "avail"]

print("account stocks")

expes = []

while True:
    date = input("enter the date today or exit to finish")

    if date.lower() == 'exit':
        break

    cat = input('enter the acc')
    budget = input('enter your budget')
    avail = input('yes or no')

all.append({
    "date": date,
    "account": cat,
    "status": avail
})

print("done")