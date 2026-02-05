"""
Financial Ratios and Capital Structure Analysis
"""

from typing import Dict


# Liquidity Ratios
def current_ratio(current_assets: float, current_liabilities: float) -> float:
    """Current Ratio = Current Assets / Current Liabilities"""
    return current_assets / current_liabilities


def quick_ratio(current_assets: float, inventory: float, current_liabilities: float) -> float:
    """Quick Ratio = (Current Assets - Inventory) / Current Liabilities"""
    return (current_assets - inventory) / current_liabilities


def cash_ratio(cash: float, current_liabilities: float) -> float:
    """Cash Ratio = Cash / Current Liabilities"""
    return cash / current_liabilities


# Profitability Ratios
def gross_margin(revenue: float, cogs: float) -> float:
    """Gross Margin = (Revenue - COGS) / Revenue"""
    return (revenue - cogs) / revenue


def operating_margin(operating_income: float, revenue: float) -> float:
    """Operating Margin = Operating Income / Revenue"""
    return operating_income / revenue


def net_margin(net_income: float, revenue: float) -> float:
    """Net Margin = Net Income / Revenue"""
    return net_income / revenue


def return_on_assets(net_income: float, total_assets: float) -> float:
    """ROA = Net Income / Total Assets"""
    return net_income / total_assets


def return_on_equity(net_income: float, shareholders_equity: float) -> float:
    """ROE = Net Income / Shareholders' Equity"""
    return net_income / shareholders_equity


def return_on_invested_capital(nopat: float, invested_capital: float) -> float:
    """ROIC = NOPAT / Invested Capital"""
    return nopat / invested_capital


# Leverage Ratios
def debt_to_equity(total_debt: float, shareholders_equity: float) -> float:
    """D/E Ratio = Total Debt / Shareholders' Equity"""
    return total_debt / shareholders_equity


def debt_to_assets(total_debt: float, total_assets: float) -> float:
    """Debt Ratio = Total Debt / Total Assets"""
    return total_debt / total_assets


def debt_to_capital(total_debt: float, shareholders_equity: float) -> float:
    """Debt to Capital = Debt / (Debt + Equity)"""
    return total_debt / (total_debt + shareholders_equity)


def equity_multiplier(total_assets: float, shareholders_equity: float) -> float:
    """Equity Multiplier = Total Assets / Shareholders' Equity"""
    return total_assets / shareholders_equity


def interest_coverage(ebit: float, interest_expense: float) -> float:
    """Interest Coverage = EBIT / Interest Expense"""
    if interest_expense == 0:
        return float('inf')
    return ebit / interest_expense


# Efficiency Ratios
def asset_turnover(revenue: float, total_assets: float) -> float:
    """Asset Turnover = Revenue / Total Assets"""
    return revenue / total_assets


def inventory_turnover(cogs: float, average_inventory: float) -> float:
    """Inventory Turnover = COGS / Average Inventory"""
    return cogs / average_inventory


def receivables_turnover(revenue: float, average_receivables: float) -> float:
    """Receivables Turnover = Revenue / Average Receivables"""
    return revenue / average_receivables


def days_inventory(inventory_turnover_ratio: float) -> float:
    """Days Inventory = 365 / Inventory Turnover"""
    return 365 / inventory_turnover_ratio


def days_receivables(receivables_turnover_ratio: float) -> float:
    """Days Receivables = 365 / Receivables Turnover"""
    return 365 / receivables_turnover_ratio


# Valuation Ratios
def price_to_earnings(price: float, eps: float) -> float:
    """P/E Ratio = Price / EPS"""
    return price / eps


def price_to_book(price: float, book_value_per_share: float) -> float:
    """P/B Ratio = Price / Book Value per Share"""
    return price / book_value_per_share


def ev_to_ebitda(enterprise_value: float, ebitda: float) -> float:
    """EV/EBITDA = Enterprise Value / EBITDA"""
    return enterprise_value / ebitda


def enterprise_value(market_cap: float, total_debt: float, cash: float) -> float:
    """EV = Market Cap + Total Debt - Cash"""
    return market_cap + total_debt - cash


# DuPont Analysis
def dupont_roe(net_margin: float, asset_turnover: float, equity_multiplier: float) -> float:
    """
    DuPont ROE = Net Margin * Asset Turnover * Equity Multiplier
    ROE = (Net Income/Sales) * (Sales/Assets) * (Assets/Equity)
    """
    return net_margin * asset_turnover * equity_multiplier


def dupont_analysis(net_income: float, revenue: float, total_assets: float,
                    shareholders_equity: float) -> Dict[str, float]:
    """
    Complete DuPont analysis breakdown.
    """
    nm = net_income / revenue
    at = revenue / total_assets
    em = total_assets / shareholders_equity
    roe = nm * at * em

    return {
        'net_margin': nm,
        'asset_turnover': at,
        'equity_multiplier': em,
        'roe': roe
    }


# Capital Structure
def wacc(cost_of_equity: float, cost_of_debt: float, tax_rate: float,
         market_value_equity: float, market_value_debt: float) -> float:
    """
    WACC = (E/V) * Re + (D/V) * Rd * (1 - T)
    """
    total_value = market_value_equity + market_value_debt
    weight_equity = market_value_equity / total_value
    weight_debt = market_value_debt / total_value

    return weight_equity * cost_of_equity + weight_debt * cost_of_debt * (1 - tax_rate)


def capm(risk_free_rate: float, beta: float, market_return: float) -> float:
    """
    CAPM: Re = Rf + Beta * (Rm - Rf)
    """
    return risk_free_rate + beta * (market_return - risk_free_rate)


def unlevered_beta(levered_beta: float, tax_rate: float, debt_to_equity: float) -> float:
    """
    Unlevered Beta = Levered Beta / (1 + (1-T) * D/E)
    """
    return levered_beta / (1 + (1 - tax_rate) * debt_to_equity)


def levered_beta(unlevered_beta: float, tax_rate: float, debt_to_equity: float) -> float:
    """
    Levered Beta = Unlevered Beta * (1 + (1-T) * D/E)
    """
    return unlevered_beta * (1 + (1 - tax_rate) * debt_to_equity)


def cost_of_debt_after_tax(cost_of_debt: float, tax_rate: float) -> float:
    """After-tax cost of debt = Rd * (1 - T)"""
    return cost_of_debt * (1 - tax_rate)
