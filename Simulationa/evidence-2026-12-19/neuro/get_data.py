"""Fetch research inputs only. No redistribution. Use a dedicated cache."""
import csv, math, hashlib, argparse
from pathlib import Path
from urllib.request import Request, urlopen
HERE=Path(__file__).resolve().parent
GIT="https://raw.githubusercontent.com/OpenNeuroDatasets/ds004541/bd11676d83074ffae1e1f78c5d3ba2c3142d0f46/"
S3="https://s3.amazonaws.com/openneuro.org/ds004541/"
SLEEP="https://physionet.org/files/sleep-edfx/1.0.0/sleep-cassette/"
def check(b,msg):
    if not b:
        raise ValueError(msg)
def hashfile(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
def read_tsv(path):
    with path.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f,delimiter="\t"))
def windows(path):
    records=read_tsv(path)
    for tag in ("baseline","loc"):
        start,=[float(x["onset"]) for x in records if x["trial_type"]==tag]
        k=math.ceil((start+10)/.4)
        check(k*.4+30 < min(float(x["onset"]) for x in records if float(x["onset"])>start),"event overlap")
        yield tag,k
def sources(cache):
    for line in (HERE/"digests.txt").read_text().splitlines():
        _,name=line.split()
        yield name,SLEEP+name,None
    for n in ("02","03"):
        base=f"sub-{n}/ses-01/eeg/sub-{n}_ses-01_task-anesthesia_"
        for suffix in ("events.tsv","channels.tsv"):
            yield n+suffix,GIT+base+suffix,None
        yield n+"head",S3+base+"eeg.edf",(0,18175)
        for tag,k in windows(cache/(n+"events.tsv")):
            yield n+tag,S3+base+"eeg.edf",(18176+k*55224,18176+(k+75)*55224-1)
def expected():
    return {n:h for p in ("digests.txt","range_hashes.txt") if (HERE/p).exists()
            for h,n in [l.split() for l in (HERE/p).read_text().splitlines()]}
def main(cache):
    cache.mkdir(parents=True,exist_ok=True)
    for n,url,span in sources(cache):
        path=cache/n
        if not path.exists():
            headers={"Range":"bytes=%d-%d"%span} if span else {}
            with urlopen(Request(url,headers=headers),timeout=120) as response:
                if span:
                    check(response.status==206 and response.headers['Content-Range'].startswith("bytes %d-%d/"%span),"range")
                b=response.read(60000000)
                if span: check(len(b)==span[1]-span[0]+1,"size")
            check(n in expected() and hashlib.sha256(b).hexdigest()==expected()[n],n)
            path.write_bytes(b)
        check(hashfile(path)==expected()[n],n)
        print(n,flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("cache",type=Path)
    main(p.parse_args().cache)
