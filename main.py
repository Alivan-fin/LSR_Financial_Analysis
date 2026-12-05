
import csv

with open("data/lsr_financial_data.csv", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        year = int(row["year"])
        revenue = int(row["revenue"])
        gross_profit = int(row["gross_profit"])
        operating_result = int(row["operating_result"])
        net_income = int(row["net_income"])
        depreciation = int(row["depreciation_amortisation"])

        long_term_debt = int(row["long_term_debt"])
        short_term_debt = int(row["short_term_debt"])
        cash = int(row["cash_and_equivalents_excl_escrow"])

        # Расчет показателей
        ebitda = operating_result + depreciation

        gross_margin = gross_profit / revenue * 100
        operating_margin = operating_result / revenue * 100
        ebitda_margin = ebitda / revenue * 100
        net_margin = net_income / revenue * 100

        total_debt = long_term_debt + short_term_debt
        net_debt = total_debt - cash
        debt_to_ebitda = total_debt / ebitda
        net_debt_to_ebitda = net_debt / ebitda
        interest_paid = abs(int(row["interest_paid"]))
        interest_coverage = ebitda / interest_paid

        cfo = int(row["operating_cash_flow_excl_escrow"])
        capex = int(row["capex_ppe_and_intangibles"])

        if row["operating_profit_before_wc"] not in (None, ""):
            operating_profit_before_wc = int(row["operating_profit_before_wc"])
            tax_paid = int(row["tax_paid"])
            interest_paid_cash = int(row["interest_paid_cash"])
        else:
            operating_profit_before_wc = None
            tax_paid = None
            interest_paid_cash = None

        cash_flow_after_capex = cfo + capex

        if row["change_in_inventories"] not in (None, ""):
            change_in_inventories = int(row["change_in_inventories"])
            change_in_receivables = int(row["change_in_receivables"])
            change_in_payables = int(row["change_in_payables"])
            change_in_reserves = int(row["change_in_reserves"])

            working_capital_effect = (
                change_in_inventories
                + change_in_receivables
                + change_in_payables
                + change_in_reserves
            )
        else:
            working_capital_effect = None

        if operating_profit_before_wc is not None:
                cfo_before_tax_and_interest = (
                    operating_profit_before_wc + working_capital_effect
            )
        else:
            cfo_before_tax_and_interest = None

        if cfo_before_tax_and_interest is not None:
            calculated_cfo = (
                cfo_before_tax_and_interest
                + tax_paid
                + interest_paid_cash
            )
        else:
            calculated_cfo = None

        print(f"\nГод: {year}")
        print(f"EBITDA: {ebitda}")
        print(f"Валовая рентабельность: {gross_margin:.2f}%")
        print(f"Операционная рентабельность: {operating_margin:.2f}%")
        print(f"Рентабельность EBITDA: {ebitda_margin:.2f}%")
        print(f"Чистая рентабельность: {net_margin:.2f}%")
        print(f"Чистый долг: {net_debt}")
        print(f"Долг / EBITDA: {debt_to_ebitda:.2f}x")
        print(f"Чистый долг / EBITDA: {net_debt_to_ebitda:.2f}x")
        print(f"Покрытие процентов EBITDA: {interest_coverage:.2f}x")
        print(f"CFO: {cfo}")
        print(f"Денежный поток после CapEx: {cash_flow_after_capex}")
        if working_capital_effect is not None:
            print(f"Влияние оборотного капитала и резервов: {working_capital_effect}")
        if cfo_before_tax_and_interest is not None:
            print(f"CFO до налогов и процентов: {cfo_before_tax_and_interest}")
        if calculated_cfo is not None:
            print(f"Расчетный CFO: {calculated_cfo}")
            print(f"Фактический CFO: {cfo}")
            print(f"Разница: {cfo - calculated_cfo}")
            