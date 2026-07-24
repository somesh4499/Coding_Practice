# Most Repeated Character
#text = "dataengineering"
from collections import Counter
text= "dataengineering"
count=Counter(text)
print(f"Most repeated character {count.most_common(1)}")