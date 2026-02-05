"""
Time Value of Money Functions
PV, FV, NPV, IRR, Annuities, and related calculations
"""

import numpy as np
import numpy_financial as npf
from typing import List, Tuple, Optional
from datetime import date


def present_value(fv: float, rate: float, periods: int) -> float:
    """
    Calculate present value of a future amount.
    PV = FV / (1 + r)^n
    """
    return fv / ((1 + rate) ** periods)


def future_value(pv: float, rate: float, periods: int, continuous: bool = False) -> float:
    """
    Calculate future value of a present amount.
    Discrete: FV = PV * (1 + r)^n
    Continuous: FV = PV * e^(r*n)
    """
    if continuous:
        return pv * np.exp(rate * periods)
    return pv * ((1 + rate) ** periods)


def net_present_value(rate: float, cash_flows: List[float]) -> float:
    """
    Calculate NPV of a series of cash flows.
    NPV = sum(CF_t / (1+r)^t) for t = 0 to n

    Note: Unlike Excel's NPV, this includes CF at t=0
    """
    return npf.npv(rate, cash_flows)


def internal_rate_of_return(cash_flows: List[float]) -> Optional[float]:
    """
    Calculate IRR of a series of cash flows.
    Returns None if no real IRR exists.
    """
    try:
        irr = npf.irr(cash_flows)
        if np.isnan(irr):
            return None
        return irr
    except:
        return None


def npv_profile(cash_flows: List[float], rate_range: Tuple[float, float] = (-0.5, 1.0),
                num_points: int = 100) -> Tuple[np.ndarray, np.ndarray]:
    """
    Generate NPV values across a range of discount rates for plotting.
    Returns (rates, npvs)
    """
    rates = np.linspace(rate_range[0], rate_range[1], num_points)
    npvs = [net_present_value(r, cash_flows) for r in rates]
    return rates, np.array(npvs)


def annuity_pv(payment: float, rate: float, periods: int, annuity_due: bool = False) -> float:
    """
    Calculate present value of an annuity.
    Ordinary annuity: PV = PMT * [(1 - (1+r)^-n) / r]
    Annuity due: multiply by (1+r)
    """
    if rate == 0:
        pv = payment * periods
    else:
        pv = payment * (1 - (1 + rate) ** (-periods)) / rate

    if annuity_due:
        pv *= (1 + rate)
    return pv


def annuity_fv(payment: float, rate: float, periods: int, annuity_due: bool = False) -> float:
    """
    Calculate future value of an annuity.
    Ordinary annuity: FV = PMT * [((1+r)^n - 1) / r]
    Annuity due: multiply by (1+r)
    """
    if rate == 0:
        fv = payment * periods
    else:
        fv = payment * ((1 + rate) ** periods - 1) / rate

    if annuity_due:
        fv *= (1 + rate)
    return fv


def annuity_payment(pv: float, rate: float, periods: int, annuity_due: bool = False) -> float:
    """
    Calculate payment for a given present value (loan payment).
    PMT = PV * [r / (1 - (1+r)^-n)]
    """
    if annuity_due:
        pv = pv / (1 + rate)

    if rate == 0:
        return pv / periods
    return pv * rate / (1 - (1 + rate) ** (-periods))


def perpetuity_pv(payment: float, rate: float, growth_rate: float = 0) -> float:
    """
    Calculate present value of a perpetuity.
    No growth: PV = PMT / r
    With growth (Gordon Growth): PV = PMT / (r - g)
    """
    if growth_rate >= rate:
        raise ValueError("Growth rate must be less than discount rate for perpetuity")
    return payment / (rate - growth_rate)


def loan_amortization_schedule(principal: float, annual_rate: float, periods: int,
                                periods_per_year: int = 12) -> List[dict]:
    """
    Generate a loan amortization schedule.
    Returns list of dicts with period, payment, interest, principal, balance
    """
    periodic_rate = annual_rate / periods_per_year
    payment = annuity_payment(principal, periodic_rate, periods)

    schedule = []
    balance = principal

    for period in range(1, periods + 1):
        interest = balance * periodic_rate
        principal_payment = payment - interest
        balance -= principal_payment

        # Handle floating point precision for final payment
        if period == periods:
            principal_payment += balance
            balance = 0

        schedule.append({
            'period': period,
            'payment': payment,
            'interest': interest,
            'principal': principal_payment,
            'balance': max(0, balance)
        })

    return schedule


def xnpv(rate: float, cash_flows: List[float], dates: List[date]) -> float:
    """
    Calculate NPV with irregular dates (like Excel's XNPV).
    """
    if len(cash_flows) != len(dates):
        raise ValueError("Cash flows and dates must have same length")

    base_date = dates[0]
    npv = 0

    for cf, d in zip(cash_flows, dates):
        days = (d - base_date).days
        years = days / 365.0
        npv += cf / ((1 + rate) ** years)

    return npv


def xirr(cash_flows: List[float], dates: List[date], guess: float = 0.1) -> Optional[float]:
    """
    Calculate IRR with irregular dates (like Excel's XIRR).
    Uses Newton-Raphson iteration.
    """
    from scipy.optimize import brentq

    if len(cash_flows) != len(dates):
        raise ValueError("Cash flows and dates must have same length")

    try:
        # Try to find root between -0.99 and 10 (allowing for -99% to 1000% IRR)
        irr = brentq(lambda r: xnpv(r, cash_flows, dates), -0.99, 10)
        return irr
    except:
        return None


def effective_annual_rate(nominal_rate: float, periods_per_year: int) -> float:
    """
    Convert nominal rate to effective annual rate.
    EAR = (1 + r/n)^n - 1
    """
    return (1 + nominal_rate / periods_per_year) ** periods_per_year - 1


def continuous_to_discrete(continuous_rate: float, periods_per_year: int = 1) -> float:
    """
    Convert continuous compounding rate to discrete rate.
    """
    return np.exp(continuous_rate / periods_per_year) - 1
