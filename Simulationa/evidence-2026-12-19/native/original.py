"""Recount original fixed test predictions from four source ZIP files, Python 3.10+."""
import csv
import hashlib
import io
from pathlib import Path
import sys
from zipfile import ZipFile

CODES = ['v01', 'v02_six', 'v02_five', 'v03']
COLUMNS = ['version','suite','score','test_n','positive','negative','tp','tn','traps','trap_fp',
           'threshold','archived_BA','recount_BA','matches_1e_10']
FILES = ['holdout_thresholds.csv','holdout_thresholds.csv','even_odd_holdout.csv','cal_val_test_thresholds.csv']
BA = ['balanced_accuracy_holdout','test_bal_acc','ba_test','test_bal_acc']


def unique(z, suffix):
    name, = [p for p in z.namelist() if p.endswith(suffix)]
    body = z.read(name)
    return list(csv.DictReader(io.StringIO(body.decode()))), hashlib.sha256(body).hexdigest()


def rows(archives):
    if len(archives)!=4:
        raise ValueError('Supply four original ZIP files in the README order')
    for i, path in enumerate(archives):
        with ZipFile(path) as z:
            data, digest = unique(z, '_raw_results.csv')
            if len(data) != [470,1035,1172,2072][i]:
                raise ValueError('Unexpected row count')
            table, summary_digest = unique(z, FILES[i])
            if i==2:
                prior = digest
            if i==3 and prior != unique(z, '_raw_results_fixed_input.csv')[1]:
                raise ValueError('Changed input version')
        print(CODES[i], digest, summary_digest, file=sys.stderr)
        for a in table:
            s = a['suite']
            group = [r for r in data if r['suite']==s or s=='ALL']
            hold = [r for r in group if int(r['seed'])%2] if i<3 else [r for r in group if r['split']=='blind_test']
            h = float(a['threshold_trained_even_seeds' if i==0 else 'threshold'])
            label = [int(r['label_emergent' if i==0 else 'label']) for r in hold]
            trap = [r['variant']=='trap' if i==0 else int(r['trap'])==1 for r in hold]
            flag = [float(r[a['metric']])>=h for r in hold]
            positives = sum(label)
            negatives = len(hold)-positives
            tp = sum(f and y for f,y in zip(flag,label))
            tn = sum(not f and not y for f,y in zip(flag,label))
            tfp = sum(f and y for f,y in zip(flag,trap))
            score = (tp/positives+tn/negatives)/2
            ref = float(a[BA[i]])
            yield [CODES[i],s,a['metric'],len(hold),positives,negatives,tp,tn,sum(trap),tfp,
                   h,ref,score,int(abs(score-ref)<1e-10)]


if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(COLUMNS)
    out.writerows(rows([Path(a) for a in sys.argv[1:]]))
