from analytics.trend_analyzer import get_skill_trends
from config import USER_SKILLS

def skill_gap_analysis():

    market = get_skill_trends()

    if not market:
        return []

    gap_scores = []

    for skill, demand in market.items():

        if skill not in USER_SKILLS:
            gap_scores.append((skill, round(demand, 2)))

    gap_scores.sort(key=lambda x: x[1], reverse=True)

    return gap_scores[:10]