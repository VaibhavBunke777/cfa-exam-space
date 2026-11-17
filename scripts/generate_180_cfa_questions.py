import json

s1_topics = {
    'Ethical and Professional Standards': 22,
    'Quantitative Methods': 22,
    'Economics': 14,
    'Financial Statement Analysis': 22,
    'Corporate Finance': 10
}

s2_topics = {
    'Equities': 22,
    'Fixed Income': 22,
    'Derivatives and Risk Management': 14,
    'Alternative Investments': 14,
    'Portfolio Construction': 18
}

print(f"Total Session 1: {sum(s1_topics.values())}")
print(f"Total Session 2: {sum(s2_topics.values())}")
print(f"Total Exam: {sum(s1_topics.values()) + sum(s2_topics.values())}")
