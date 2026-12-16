"""English translations of news stories. One dict per story id, in part_*.py files.
Fields: t=title, f=[(label,value)...] same order as the Arabic facts, b=[paragraphs] same order,
l=[link titles] same order, lu=[(title,value)] lineups, c=dict(h1=..,sub=..,big=..,tag=..) for the banner image."""
import glob, importlib, os, sys
EN = {}
_here = os.path.dirname(os.path.abspath(__file__))
for _f in sorted(glob.glob(os.path.join(_here, "part_*.py"))):
    _m = importlib.import_module("news_en." + os.path.basename(_f)[:-3])
    EN.update(_m.EN)
