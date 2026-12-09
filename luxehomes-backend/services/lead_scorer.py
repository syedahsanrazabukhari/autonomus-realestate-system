def calculate_score(budget: str, timeline: str, viewed_ids: list) -> int:
    """Calculate lead score based on budget, timeline, and engagement"""
    score = 0

    # Budget signal (0-25 points)
    try:
        # Extract numeric value from budget string like "1.5-2 crore" or "50 lakh"
        budget_lower = budget.lower()
        if 'crore' in budget_lower:
            amount = float(budget_lower.split('-')[0].replace('crore', '').strip())
            if amount >= 3:
                score += 25
            elif amount >= 1:
                score += 15
            else:
                score += 5
        elif 'lakh' in budget_lower:
            amount = float(budget_lower.split('-')[0].replace('lakh', '').strip())
            if amount >= 100:  # 1 crore = 100 lakh
                score += 15
            elif amount >= 50:
                score += 10
            else:
                score += 5
    except (ValueError, IndexError, AttributeError):
        pass

    # Timeline urgency (0-30 points)
    tl = (timeline or '').lower()
    if 'immediate' in tl or 'asap' in tl or 'urgent' in tl:
        score += 30
    elif '1 month' in tl or '2 month' in tl or 'soon' in tl:
        score += 20
    elif '3 month' in tl or '6 month' in tl:
        score += 10
    elif 'exploring' in tl or 'just looking' in tl:
        score += 5

    # Engagement - viewed properties (0-20 points)
    if len(viewed_ids) >= 5:
        score += 20
    elif len(viewed_ids) >= 3:
        score += 15
    elif len(viewed_ids) >= 1:
        score += 10

    return min(score, 100)

def score_label(score: int) -> str:
    """Get human-readable label for score"""
    if score >= 75:
        return '🔥 HOT — Call within 1 hour'
    if score >= 50:
        return '🔶 WARM — Call within 24 hours'
    return '❄️ COLD — Add to WhatsApp drip'
