"""
Bond Pricing and Analysis Functions
"""

import numpy as np
from scipy.optimize import brentq
from typing import List, Tuple


def bond_price(face_value: float, coupon_rate: float, ytm: float,
               years_to_maturity: int, frequency: int = 2) -> float:
    """
    Calculate bond price given YTM.

    Parameters:
    - face_value: Par value of the bond
    - coupon_rate: Annual coupon rate (as decimal)
    - ytm: Yield to maturity (as decimal)
    - years_to_maturity: Years until bond matures
    - frequency: Coupon payments per year (default 2 for semi-annual)
    """
    periods = years_to_maturity * frequency
    coupon = (face_value * coupon_rate) / frequency
    discount_rate = ytm / frequency

    # PV of coupon payments
    if discount_rate == 0:
        pv_coupons = coupon * periods
    else:
        pv_coupons = coupon * (1 - (1 + discount_rate) ** (-periods)) / discount_rate

    # PV of face value
    pv_face = face_value / ((1 + discount_rate) ** periods)

    return pv_coupons + pv_face


def bond_ytm(price: float, face_value: float, coupon_rate: float,
             years_to_maturity: int, frequency: int = 2) -> float:
    """
    Calculate yield to maturity given bond price.
    """
    def objective(ytm):
        return bond_price(face_value, coupon_rate, ytm, years_to_maturity, frequency) - price

    # Search for YTM between -50% and 100%
    try:
        ytm = brentq(objective, -0.5, 1.0)
        return ytm
    except:
        return None


def bond_duration(face_value: float, coupon_rate: float, ytm: float,
                  years_to_maturity: int, frequency: int = 2) -> Tuple[float, float]:
    """
    Calculate Macaulay and Modified duration.

    Returns: (macaulay_duration, modified_duration)
    """
    periods = years_to_maturity * frequency
    coupon = (face_value * coupon_rate) / frequency
    discount_rate = ytm / frequency

    price = bond_price(face_value, coupon_rate, ytm, years_to_maturity, frequency)

    # Weighted sum of time periods
    weighted_sum = 0
    for t in range(1, periods + 1):
        cf = coupon
        if t == periods:
            cf += face_value
        pv_cf = cf / ((1 + discount_rate) ** t)
        weighted_sum += t * pv_cf

    # Macaulay duration in periods, convert to years
    macaulay = weighted_sum / price / frequency

    # Modified duration
    modified = macaulay / (1 + discount_rate)

    return macaulay, modified


def bond_convexity(face_value: float, coupon_rate: float, ytm: float,
                   years_to_maturity: int, frequency: int = 2) -> float:
    """
    Calculate bond convexity.
    """
    periods = years_to_maturity * frequency
    coupon = (face_value * coupon_rate) / frequency
    discount_rate = ytm / frequency

    price = bond_price(face_value, coupon_rate, ytm, years_to_maturity, frequency)

    convexity_sum = 0
    for t in range(1, periods + 1):
        cf = coupon
        if t == periods:
            cf += face_value
        pv_cf = cf / ((1 + discount_rate) ** t)
        convexity_sum += t * (t + 1) * pv_cf

    convexity = convexity_sum / (price * (1 + discount_rate) ** 2 * frequency ** 2)

    return convexity


def bond_price_change(modified_duration: float, convexity: float,
                      yield_change: float) -> float:
    """
    Estimate percentage price change using duration and convexity.

    Returns: Percentage price change (as decimal)
    """
    # First-order (duration) effect
    duration_effect = -modified_duration * yield_change

    # Second-order (convexity) effect
    convexity_effect = 0.5 * convexity * (yield_change ** 2)

    return duration_effect + convexity_effect


def current_yield(face_value: float, coupon_rate: float, price: float) -> float:
    """
    Calculate current yield.
    Current Yield = Annual Coupon / Price
    """
    annual_coupon = face_value * coupon_rate
    return annual_coupon / price


def bond_cash_flows(face_value: float, coupon_rate: float,
                    years_to_maturity: int, frequency: int = 2) -> List[dict]:
    """
    Generate bond cash flow schedule.
    """
    periods = years_to_maturity * frequency
    coupon = (face_value * coupon_rate) / frequency

    cash_flows = []
    for t in range(1, periods + 1):
        year = t / frequency
        cf = coupon
        if t == periods:
            cf += face_value
        cash_flows.append({
            'period': t,
            'year': year,
            'coupon': coupon,
            'principal': face_value if t == periods else 0,
            'total': cf
        })

    return cash_flows


def credit_spread(corporate_ytm: float, risk_free_ytm: float) -> float:
    """
    Calculate credit spread (default risk premium).
    """
    return corporate_ytm - risk_free_ytm


def zero_coupon_bond_price(face_value: float, ytm: float, years_to_maturity: float) -> float:
    """
    Price a zero-coupon bond.
    """
    return face_value / ((1 + ytm) ** years_to_maturity)


def spot_rate_from_zero_price(price: float, face_value: float, years: float) -> float:
    """
    Calculate spot rate from zero-coupon bond price.
    """
    return (face_value / price) ** (1 / years) - 1
