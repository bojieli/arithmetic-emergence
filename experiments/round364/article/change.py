from pathlib import Path
p=Path('article.md')
s=p.read_text()
i=s.index('**TL;DR**');j=s.index('## 1.',i)
s=s[:i]+'''**TL;DR** One rule produces measurable modular multiplication and a field close to the inverse-square prediction, but removing the multiplication loop preserves that field and the rule predicts only half the expected light bending.

'''+s[j:]
i=s.index('**Does the same interaction predict')
s=s[:i]+'''**Is multiplication necessary for this field?** We changed the north step to add one to the counter at every column. East and north now commute. Traveling around a rectangle leaves the counter unchanged. Subtracting the north coordinate from the counter label turns this graph into five independent spatial grids.

We repeated the comparison with equal initial energy and the same spatial envelope, omitting the zero spatial momentum in both runs. At four packet widths, the late radial gradient was 0.99755 times the point-source prediction with multiplication and 0.99741 without it. Both packets retained over 99.6% of their energy inside the measurement radius over that interval.

The choice of packet matters. On the independent grids the second packet corresponds to an oscillating spatial pattern. A smooth pulse on those same grids spread outward, leaving less than 0.01% of its energy inside the radius. Comparing only to that pulse would have confused the loss of a concentrated source with the loss of multiplication.

'''+s[i:]
s=s.replace('The arithmetic alone therefore cannot determine all the physical laws tested here.', 'The arithmetic alone therefore cannot determine all the physical laws tested here. The converse also fails for the weak exterior field. Observing that field would not tell us whether the multiplication loop exists.')
s=s.replace('a field close to the inverse-square prediction','a field with a nearly inverse-square radial gradient')
p.write_text(s)
