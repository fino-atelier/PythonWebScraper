# 👇🏻 YOUR CODE 👇🏻:

# /YOUR CODE

# 1. 연간 매출 계산
def get_yearly_revenue(monthly_revenue_param):
    return monthly_revenue_param * 12

# 2 연간 비용 계산
def get_yearly_expenses(monthly_expenses_param):
    return monthly_expenses_param * 12

# 3. 세금 계산
def get_tax_amount(profit_param):
    if profit_param > 100000:
        return profit_param * 0.25
    else:
        return profit_param * 0.15

# 4. 세액 공제 적용
def apply_tax_credits(tax_amount_param, tax_credits_param):
    return tax_amount_param * tax_credits_param




# BLUEPRINT | DONT EDIT

monthly_revenue = 5500000
monthly_expenses = 2700000
tax_credits = 0.01

yearly_revenue = get_yearly_revenue(monthly_revenue)
yearly_expenses = get_yearly_expenses(monthly_expenses)

profit = yearly_revenue - yearly_expenses

tax_amount = get_tax_amount(profit)

final_tax_amount = tax_amount - apply_tax_credits(tax_amount, tax_credits)

print(f"Your tax bill is: ${final_tax_amount}")

# /BLUEPRINT