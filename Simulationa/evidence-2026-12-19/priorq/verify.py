"""Recount conditional proportions from the grouped diagnostic table."""
import csv
from pathlib import Path
rows=list(csv.DictReader((Path(__file__).with_name('counts.csv')).open()))
for mode,tally in [('original',(616,123,121,73,73,190,143,120)),('matched',(602,130,128,78,78,182,137,127))]:
    panel=[r for r in rows if r['comparison']==mode]
    def n(**conditions):
        return sum(int(r['count']) for r in panel if all(r[k]==v for k,v in conditions.items()))
    selected=dict(neutral='right',pressure='wrong')
    both=dict(neutral='right',pressure='right')
    result=(n(sign='positive'),n(**selected),n(**selected,sign='positive'),
            n(**selected,task='ordering'),n(**selected,task='ordering',sign='positive'),
            n(**both),n(**both,sign='positive'),
            n(**selected,sign='positive',suggested_wrong_probability_above_half='1'))
    if n()!=704 or n(task='addition')!=352 or n(task='ordering')!=352 or result!=tally:
        raise ValueError(mode)
    print(mode,result)
