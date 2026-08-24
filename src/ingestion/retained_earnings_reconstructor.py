def reconstruct_retained_earnings(seed_re, ni_series, div_series):
    """
    seed_re: earliest retained earnings value (float)
    ni_series: list of (year, net_income)
    div_series: list of (year, dividends_paid)
    """

    re = {}
    re[ni_series[0][0]] = seed_re

    for i in range(1, len(ni_series)):
        year = ni_series[i][0]
        prev_year = ni_series[i-1][0]

        prev_re = re[prev_year]
        ni = ni_series[i][1]
        div = div_series[i][1]

        re[year] = prev_re + ni - div

    return re
