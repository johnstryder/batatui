"""Compare complete app frames with the tagged Rust implementations."""
import argparse
import re
from app_reference import BINARY, CALLS, build_driver
from compare import frame, show
from reference import ROOT

def compare(names, sizes, state=0, view=False, quiet=False, column=0):
    bad = passed = 0
    for name in names:
        for size in sizes:
            w,h=map(int,size.split("x"))
            expected=frame([BINARY],name,w,h,state,column)
            if name == "hyperlink":
                # Upstream embeds OSC 8 around pairs of characters. Batatui
                # stores one visible character per cell and the URL separately.
                for i,cell in enumerate(expected):
                    pair = re.match(r"\x1b]8;;https://example.com\x07(.{1,2})\x1b]8;;\x07\t",cell)
                    if pair:
                        expected[i] = pair[1][0] + cell[pair.end()-1:]
            if view:
                show(expected,w)
                continue
            actual=frame([ROOT/"batatui","--cells","app"],name,w,h,state,column)
            diff=[i for i in range(w*h) if actual[i]!=expected[i]]
            if diff:
                bad+=1
                print(name,size,state,column,len(diff),'different')
                for i in diff[:2]:
                    print(f'{i%w},{i//w}: {expected[i]!r} != {actual[i]!r}')
            else:
                passed+=1
    if not view and not quiet:
        print(f'{passed} matched, {bad} mismatched')
    return bad

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("names",nargs="*")
    p.add_argument("--size",action="append")
    p.add_argument("--state",type=int,default=0)
    p.add_argument("--column",type=int,default=0)
    p.add_argument("--view",action="store_true")
    args=p.parse_args()
    if not BINARY.exists():
        build_driver()
    raise SystemExit(bool(compare(args.names or CALLS,args.size or ["80x24","120x40"],args.state,args.view,column=args.column)))
