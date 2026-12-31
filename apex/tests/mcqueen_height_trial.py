"""Export the suggested 86 percent variant to a separate comparison folder.
Run from the cars directory after tests/deck_height.py --save.
"""
import os,sys,json
from pathlib import Path
sys.path.insert(0,'src')
import mcqueen_form as model
from pack import export
dest=Path('../dev/film06/builds/md')
os.environ['APEX_CANDIDATE_DIR']=str(dest)
f=json.loads(Path('../docs/McQueenHeight.json').read_text())['minimum']['dropFraction']
assert 0.7<f<1.
basis=model.drop
model.drop=lambda y:basis(y)*f
export(4,4096)
