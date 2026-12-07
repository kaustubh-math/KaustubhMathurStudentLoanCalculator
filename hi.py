def check_loan(principal, rate, term):
    if principal is None or rate is None or term is None:
        raise ValueError("All fields are required.")
    if principal <= 0:
        raise ValueError(f"Principal must be greater than 0 {CURRENCY}.")
    if not 0 <= rate <= 30:
        raise ValueError("Interest rate must be between 0% and 30%.")
    if term != int(term) or not 1 <= term <= 360:
        raise ValueError("Term must be a whole number of months from 1 to 360.")


def check_grace(grace):
    if grace is None:
        raise ValueError("Grace period is required (enter 0 if none).")
    if grace != int(grace) or not 0 <= grace <= 60:
        raise ValueError("Grace period must be a whole number of months from 0 to 60.")


class Loan:
    def __init__(self, principal, rate, term):
        check_loan(principal, rate, term)
        self.principal = principal
        self.monthly_rate = rate / 100 / 12
        self.term = int(term)

    def payment(self):
        if self.monthly_rate == 0:
            return self.principal / self.term
        growth = (1 + self.monthly_rate) ** self.term
        return self.principal * self.monthly_rate * growth / (growth - 1)

    def schedule(self):
        rows = []
        balance = self.principal
        emi = self.payment()
        for month in range(1, self.term + 1):
            interest = balance * self.monthly_rate
            paid = emi - interest
            balance = max(balance - paid, 0)
            rows.append([month, "Repayment", emi, interest, paid, balance])
        return pd.DataFrame(rows, columns=COLUMNS)


class StudentLoan(Loan):
    def __init__(self, principal, rate, term, grace):
        super().__init__(principal, rate, term)
        check_grace(grace)
        self.grace = int(grace)

    def schedule(self):
        # Grace months: pay interest only, balance stays the same.
        rows = []
        for month in range(1, self.grace + 1):
            interest = self.principal * self.monthly_rate
            rows.append([month, "Grace (interest only)", interest, interest, 0, self.principal])
        grace_df = pd.DataFrame(rows, columns=COLUMNS)

        # Repayment months: standard schedule, shifted to start after the grace period.
        repayment_df = super().schedule()
        repayment_df["Month"] += self.grace
        return pd.concat([grace_df, repayment_df], ignore_index=True)


def make_chart(df):
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(df["Month"], df["Balance (AED)"], marker=".")
    ax.set_title("Student loan balance over time")
    ax.set_xlabel("Month")
    ax.set_ylabel(f"Outstanding balance ({CURRENCY})")
    ax.grid(alpha=0.3)
    plt.close(fig)
    return fig


def calculate(principal, rate, term, grace):
    try:
        loan = StudentLoan(principal, rate, term, grace)
        df = loan.schedule()
        total_interest = df["Interest (AED)"].sum()
        summary = (
            f"**Monthly repayment:** {CURRENCY} {loan.payment():,.2f}\n\n"
            f"**Total interest:** {CURRENCY} {total_interest:,.2f}\n\n"
            f"**Total paid:** {CURRENCY} {loan.principal + total_interest:,.2f}"
        )
        # Show every money value with exactly 2 decimal places.
        display = df.copy()
        for col in MONEY_COLUMNS:
            display[col] = display[col].map(lambda x: f"{x:,.2f}")
        return summary, display, make_chart(df)
    except ValueError as err:
        return f"⚠️ Input error: {err}", None, None


with gr.Blocks() as demo:
    gr.Markdown("## Student Loan Repayment Calculator")
    with gr.Row():
        principal = gr.Number(label=f"Loan principal ({CURRENCY})", value=10000)
        rate = gr.Slider(0, 30, value=6, step=0.1, label="Annual interest rate (%)")
    with gr.Row():
        term = gr.Number(label="Repayment term (months)", value=12, precision=0)
        grace = gr.Number(label="Grace period (months, interest-only)", value=0, precision=0)
    button = gr.Button("Calculate", variant="primary")
    summary = gr.Markdown()
    table = gr.DataFrame(label="Amortization schedule")
    chart = gr.Plot(label="Balance chart")
    button.click(calculate, [principal, rate, term, grace], [summary, table, chart])
