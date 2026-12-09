#!/usr/bin/env python3
"""Publish guard for Raj's personal LinkedIn series (Raj, Dec 9, 2026).

On Dec 9, 2026 two Claude sessions each published a post to Raj's personal
LinkedIn at 7:26 and 7:30 AM. Every session must run this guard right before
any publish to his personal LinkedIn (and before his Ghimire Wall daily Note).

  python3 tools/linkedin_guard.py check  YYYY-MM-DD
      Exit 0 = nothing posted or claimed for that date. Exit 3 = STOP.
  python3 tools/linkedin_guard.py claim  YYYY-MM-DD SESSION "first line of post"
      Pulls, re-checks, writes social/linkedin/locks/DATE.json, commits, pushes,
      waits 90 s, pulls again and confirms the lock is still ours.
      Exit 0 = you hold the lock and may publish now. Exit 3 = STOP, do not publish.
  python3 tools/linkedin_guard.py done   YYYY-MM-DD POST_URN
      Records the post urn in the lock right after publishing (commit + push).

Run it from the repository root. It changes nothing but the lock file.
"""
import json, os, subprocess, sys, time, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "social/linkedin/log.json")
LOCKS = os.path.join(ROOT, "social/linkedin/locks")
STOP = 3


def git(*args, check=True):
    return subprocess.run(["git", "-C", ROOT, *args], check=check,
                          capture_output=True, text=True)


def pull():
    r = git("pull", "--rebase", "-q", check=False)
    if r.returncode != 0:
        print("STOP: git pull failed:", r.stderr.strip())
        sys.exit(STOP)


def posted_entries(date):
    try:
        log = json.load(open(LOG))
    except FileNotFoundError:
        return []
    return [e for e in log if e.get("date") == date and e.get("posted")]


def lock_path(date):
    return os.path.join(LOCKS, f"{date}.json")


def read_lock(date):
    p = lock_path(date)
    return json.load(open(p)) if os.path.exists(p) else None


def check(date, session=None):
    pull()
    problems = []
    for e in posted_entries(date):
        problems.append(f"log.json already has a posted entry for {date}: {e.get('post_urn')}")
    lk = read_lock(date)
    if lk and lk.get("session") != session:
        problems.append(f"lock for {date} is held by {lk.get('session')} since {lk.get('claimed_at_utc')}")
    if problems:
        print("STOP: " + " | ".join(problems))
        sys.exit(STOP)
    return lk


def push(msg):
    git("add", LOCKS)
    git("-c", "user.name=fiopoin", "-c", "user.email=noreply@fiopoin.com",
        "commit", "-q", "-m", msg)
    r = git("pull", "--rebase", "-q", check=False)
    if r.returncode != 0:
        git("rebase", "--abort", check=False)
        print("STOP: another session changed the lock at the same time:", r.stderr.strip())
        sys.exit(STOP)
    r = git("-c", "push.negotiate=true", "push", "-q", "origin", "main", check=False)
    if r.returncode != 0:
        print("STOP: push failed:", r.stderr.strip())
        sys.exit(STOP)


def claim(date, session, first_line):
    lk = check(date, session)
    if lk is None:
        os.makedirs(LOCKS, exist_ok=True)
        lk = {"date": date, "session": session,
              "claimed_at_utc": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
              "text_first_line": first_line, "post_urn": None}
        json.dump(lk, open(lock_path(date), "w"), indent=2)
        push(f"LinkedIn lock {date}")
    time.sleep(90)
    pull()
    lk2 = read_lock(date)
    if not lk2 or lk2.get("session") != session or posted_entries(date):
        print("STOP: lock lost or a post was logged during the wait")
        sys.exit(STOP)
    print(f"OK: lock for {date} held by {session}. Publish now, then run: done {date} <post urn>")


def done(date, urn):
    pull()
    lk = read_lock(date) or {"date": date}
    lk["post_urn"] = urn
    lk["posted_at_utc"] = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    json.dump(lk, open(lock_path(date), "w"), indent=2)
    push(f"LinkedIn lock {date}: posted {urn}")
    print("OK: recorded")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "check":
        check(a[1], a[2] if len(a) > 2 else None); print(f"OK: nothing posted or claimed for {a[1]}")
    elif len(a) == 4 and a[0] == "claim":
        claim(a[1], a[2], a[3])
    elif len(a) == 3 and a[0] == "done":
        done(a[1], a[2])
    else:
        print(__doc__); sys.exit(2)
