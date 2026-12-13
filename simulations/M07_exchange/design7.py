"""Batches selected sequentially. Inspect prior outputs before advancing."""
import sys
from scan7 import launch

CUT = [f"EX0{i}" for i in range(1,6)]
SHELL = [f"J{i}{sign}" for i in [4,5,1,2,3] for sign in ["lo","hi"]]
COMP = ["B05","A125","A150"]
MATCH = [550,575,600,625,650,675,700]


def groups(models,temps,start="fm",schedule=2):
    return [[m,8,schedule,start,temps] for m in models]


def designs():
    # Range includes ordered and weakly polarized samples. Follow up observed maxima separately.
    return {
        "long4":(77000,groups(["J4hi"],MATCH[:4],schedule=4)+groups(["J4lo"],MATCH[3:],schedule=4)+groups(["EX04"],[550,575,600,625],schedule=4)),
        "long5":(78000,groups(["J5hi"],MATCH[2:],schedule=4)+groups(["J5lo"],MATCH[:5],schedule=4)),
        "refine":(73500,groups(["EX01"],[325,350,375,425])+groups(["EX02"],[450,475,525])+
                  groups(["EX03"],[675,725,750])+groups(["EX04"],[525,575,625,675])),
        "cut":(73000,groups(CUT,[200,300,400,500,550,600,650,700,800])+
               groups(["EX04"],[300,550],"a-afm")+
               [["EX04",4,1,"fm",[550]]]),
        "j45":(74000,groups(SHELL[:4],MATCH)+groups(["EX05"],[575,625,675])),
        "j123":(75000,groups(SHELL[4:],MATCH)),
        "competition":(76000,groups(COMP,[200,300,400,450,500,550,600,650,700])+
                        groups(COMP,[200,400,500],"a-afm")+
                        groups(["B05","A150"],[200,400,500],"random")+[["B05",4,1,"fm",[500]]]),
    }


if __name__=="__main__":
    name,rate = sys.argv[1:]
    base,plan = designs()[name]
    launch(name,base,float(rate),plan)
