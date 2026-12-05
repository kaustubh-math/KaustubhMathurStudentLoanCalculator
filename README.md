# Student Loan Repayment Calculator

After the invention of fire and the wheel. this is the third best thing to ever come out of humanity.

A Gradio application that calculates a student loan's monthly repayment, total interest, total paid, amortization schedule and balance chart, in AED. Built for DBT7286 Programming and Problem-Solving (CA5), SIU Dubai.

## Required packages

- gradio
- pandas
- matplotlib
- ipywidgets

## Launch steps

1. Open `Student_Loan_Calculator.ipynb` in Google Colab, or in Jupyter.
2. Run the first code cell to install gradio and ipywidgets (restart the runtime if prompted).
3. Run the remaining cells in order. The last cell calls `demo.launch()`.
4. Local runs open at http://127.0.0.1:7860.

## Inputs

| Field | Rule |
|---|---|
| Loan principal (AED) | Greater than 0 |
| Annual interest rate (%) | 0 to 30 |
| Repayment term (months) | Whole number, 1 to 360 |
| Grace period (months, interest-only) | Whole number, 0 to 60 |

## Sample inputs

| Principal | Rate | Term | Grace | Expected |
|---|---|---|---|---|
| 10000 | 30 | 12 | 5 | Monthly 974.87; total interest 2,948.46; total paid 12,948.46 |
| 10000 | 6 | 12 | 0 | Monthly 860.66; total interest 327.97; total paid 10,327.97 |
| -1 (then 10000) | 30 | 12 | 5 | Error message, then the result above |
| 10000 | 30 | 10000 | 5 | Term error message |

## Files

- `Student_Loan_Calculator.ipynb`: the runnable notebook.
- `Final_Report_Student_Loan_Repayment_Calculator.docx`: the final report with the test log.
