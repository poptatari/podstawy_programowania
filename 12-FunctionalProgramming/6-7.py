# In ski jumping competitions, each competitor is assessed
# by five judges. Each judge can award a score from 0 to 
# 20 points. The highest and lowest scores are discarded. 
# The remaining three scores are added up to form the final 
# score obtained by the competitor.

scores = [
    (17, 15, 16, 17, 15),
    (16, 18, 19, 17, 19),
    (19, 15, 15, 19, 18),
    (18, 17, 19, 15, 16)
]

final_scores = list(map(lambda s: sum(s) - min(s) - max(s), scores))

print("Total points:", final_scores)