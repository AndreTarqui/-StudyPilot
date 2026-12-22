from recommender import (calculate_urgency,calculate_priority,calculate_study_need)
assert calculate_study_need(5)==1
assert calculate_study_need(1)==5
assert calculate_urgency(0)==5
assert calculate_urgency(7)==3
assert calculate_urgency (21)==2
assert calculate_priority(5,1,0)==5
print("Alle Test erfolgreich bestanden!")
