#!/usr/bin/env python3
"""Message bus + shared state for the reel studio.

Every run lives in reel-studio/runs/<run>/ and has two shared files:
  state.json    shared state (key-value), the single source of truth
  events.jsonl  append-only event log (the message bus / telemetry)

Usage:
  bus.py init   <run> --brief "..." [--template checklist]
  bus.py emit   <run> <agent> <type> "message" [--data '{"k":1}']
  bus.py task   <run> <agent> <queued|running|done|failed|blocked> "what"
  bus.py set    <run> key.path=value [key2=value2 ...]   (value parsed as JSON if possible)
  bus.py get    <run> [key.path]
  bus.py artifact <run> <name> <path>                     (register a produced file)
  bus.py status <run>                                     (observability dashboard)
  bus.py runs                                             (list runs)
"""
import json, os, sys, time, argparse

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "runs")
AGENTS = ["coordinator", "planner", "researcher", "editor", "designer", "validator", "memory"]


def rdir(run):
    return os.path.join(ROOT, run)


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%S")


def load(run):
    p = os.path.join(rdir(run), "state.json")
    if not os.path.exists(p):
        sys.exit(f"no run '{run}' (run: bus.py init {run} --brief ...)")
    return json.load(open(p))


def save(run, st):
    st["updated"] = now()
    p = os.path.join(rdir(run), "state.json")
    json.dump(st, open(p + ".tmp", "w"), indent=1, ensure_ascii=False)
    os.replace(p + ".tmp", p)


def emit(run, agent, typ, msg, data=None):
    ev = {"ts": now(), "agent": agent, "type": typ, "msg": msg}
    if data:
        ev["data"] = data
    with open(os.path.join(rdir(run), "events.jsonl"), "a") as f:
        f.write(json.dumps(ev, ensure_ascii=False) + "\n")
    return ev


def parse(v):
    try:
        return json.loads(v)
    except Exception:
        return v


def setpath(d, path, val):
    ks = path.split(".")
    for k in ks[:-1]:
        d = d.setdefault(k, {})
    d[ks[-1]] = val


def getpath(d, path):
    for k in path.split("."):
        d = d[k]
    return d


def status(run):
    st = load(run)
    evs = [json.loads(l) for l in open(os.path.join(rdir(run), "events.jsonl")) if l.strip()]
    print(f"RUN {run}   stage: {st.get('stage')}   template: {st.get('template')}   updated {st.get('updated')}")
    print(f"brief: {st.get('brief')}\n")
    print("AGENTS")
    for a in AGENTS:
        t = st["tasks"].get(a)
        if t:
            print(f"  {a:<12} {t['status']:<8} {t['what'][:70]}  ({t['ts'][11:]})")
    errs = [e for e in evs if e["type"] in ("error", "fail", "blocked")]
    print(f"\nMETRICS  events={len(evs)}  errors={len(errs)}  "
          f"rounds(validator)={sum(1 for e in evs if e['agent']=='validator' and e['type']=='verdict')}")
    if st.get("artifacts"):
        print("\nARTIFACTS")
        for k, v in st["artifacts"].items():
            print(f"  {k:<14} {v}")
    print("\nLAST EVENTS")
    for e in evs[-12:]:
        print(f"  {e['ts'][11:]} {e['agent']:<11} {e['type']:<9} {e['msg'][:90]}")
    if errs:
        print("\nALERTS")
        for e in errs[-5:]:
            print(f"  ! {e['ts'][11:]} {e['agent']}: {e['msg'][:100]}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd")
    ap.add_argument("args", nargs="*")
    ap.add_argument("--brief", default="")
    ap.add_argument("--template", default=None)
    ap.add_argument("--data", default=None)
    a = ap.parse_args()
    c, x = a.cmd, a.args
    if c == "runs":
        for r in sorted(os.listdir(ROOT)):
            if os.path.exists(os.path.join(ROOT, r, "state.json")):
                st = json.load(open(os.path.join(ROOT, r, "state.json")))
                print(f"{r:<32} {st.get('stage'):<12} {st.get('updated')}")
        return
    run = x[0]
    if c == "init":
        os.makedirs(rdir(run), exist_ok=True)
        st = {"run": run, "brief": a.brief, "template": a.template, "stage": "intake", "created": now(),
              "tasks": {}, "artifacts": {}, "decisions": {}, "feedback": []}
        save(run, st)
        emit(run, "coordinator", "init", f"run created: {a.brief}")
        print(rdir(run))
    elif c == "emit":
        print(json.dumps(emit(run, x[1], x[2], x[3], parse(a.data) if a.data else None), ensure_ascii=False))
    elif c == "task":
        st = load(run)
        st["tasks"][x[1]] = {"status": x[2], "what": x[3], "ts": now()}
        save(run, st)
        emit(run, x[1], "task", f"{x[2]}: {x[3]}")
    elif c == "set":
        st = load(run)
        for kv in x[1:]:
            k, v = kv.split("=", 1)
            setpath(st, k, parse(v))
        save(run, st)
        emit(run, "coordinator", "state", "set " + ", ".join(kv.split("=", 1)[0] for kv in x[1:]))
    elif c == "get":
        st = load(run)
        print(json.dumps(getpath(st, x[1]) if len(x) > 1 else st, indent=1, ensure_ascii=False))
    elif c == "artifact":
        st = load(run)
        st["artifacts"][x[1]] = x[2]
        save(run, st)
        emit(run, "coordinator", "artifact", f"{x[1]} -> {x[2]}")
    elif c == "status":
        status(run)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
