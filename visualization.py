import csv
import matplotlib.pyplot as plt

years = []
ebitda_values = []
ebitda_margins = []
net_debt_values = []
net_debt_ebitda_values = []
cfo_values = []
capex_values = []

with open("data/lsr_financial_data.csv", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        year = int(row["year"])
        operating_result = int(row["operating_result"])
        depreciation = int(row["depreciation_amortisation"])

        ebitda = operating_result + depreciation
        ebitda_margin = ebitda / int(row["revenue"]) * 100

        long_term_debt = int(row["long_term_debt"])
        short_term_debt = int(row["short_term_debt"])
        cash = int(row["cash_and_equivalents_excl_escrow"])

        net_debt = long_term_debt + short_term_debt - cash
        net_debt_ebitda = net_debt / ebitda

        cfo = int(row["operating_cash_flow_excl_escrow"])
        capex = int(row["capex_ppe_and_intangibles"])

        years.append(year)
        ebitda_values.append(ebitda)
        ebitda_margins.append(ebitda_margin)
        net_debt_values.append(net_debt)
        net_debt_ebitda_values.append(net_debt_ebitda)
        cfo_values.append(cfo)
        capex_values.append(capex)

print(years)
print(ebitda_values)

fig, ax1 = plt.subplots(figsize=(10, 5))

# Первая ось: EBITDA
ax1.plot(years, ebitda_values, marker="o", label="EBITDA")
for year, value in zip(years, ebitda_values):
    ax1.annotate(
        str(value),
        (year, value),
        textcoords="offset points",
        xytext=(0, 10),
        ha="center"
    )
ax1.set_xlabel("Year")
ax1.set_ylabel("EBITDA (RUB million)")

# Вторая ось: EBITDA Margin
ax2 = ax1.twinx()
ax2.plot(years, ebitda_margins, marker="s", linestyle="--", color="orange", label="EBITDA Margin")
ax2.set_ylabel("EBITDA Margin (%)")

# Общий заголовок и сетка
plt.title("LSR Group: EBITDA and EBITDA Margin (2020–2024)")
ax1.grid(True)

# Общая легенда
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left")

plt.savefig("charts/ebitda_margin.png", dpi=300, bbox_inches="tight")
plt.show()

fig, ax1 = plt.subplots(figsize=(10, 5))

# Первая ось: Net Debt
ax1.plot(years, net_debt_values, marker="o", label="Net Debt")
ax1.set_xlabel("Year")
ax1.set_ylabel("Net Debt (RUB million)")

# Вторая ось: Net Debt / EBITDA
ax2 = ax1.twinx()
ax2.plot(years, net_debt_ebitda_values, marker="s", linestyle="--",
         color="orange", label="Net Debt / EBITDA")
ax2.set_ylabel("Net Debt / EBITDA (x)")

plt.title("LSR Group: Net Debt and Net Debt / EBITDA (2020–2024)")
ax1.grid(True)

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left")

plt.savefig("charts/net_debt.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(10, 5))

plt.plot(years, cfo_values, marker="o", label="Operating Cash Flow")
plt.plot(years, capex_values, marker="s", linestyle="--", label="CapEx")

plt.title("LSR Group: CFO and CapEx (2020–2024)")
plt.xlabel("Year")
plt.ylabel("RUB million")

plt.axhline(0, color="black", linewidth=0.8)
plt.grid(True)
plt.legend()

plt.savefig("charts/cfo_capex.png", dpi=300, bbox_inches="tight")
plt.show()