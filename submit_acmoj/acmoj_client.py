#!/usr/bin/env python3
import argparse
import json
import os
import sys
import time
from pathlib import Path

LOG_FILE = Path(os.environ.get("SUBMISSION_LOG_FILE", "/workspace/submission_ids.log"))

def load_token(cli_token: str | None) -> str:
    if cli_token:
        return cli_token
    # Try env .env sourced
    token = os.environ.get("ACMOJ_TOKEN")
    if token:
        return token
    # Try .acmoj_token in CWD
    token_file = Path(".acmoj_token")
    if token_file.exists():
        return token_file.read_text().strip()
    raise SystemExit("ACMOJ token not found. Pass --token, export ACMOJ_TOKEN, or create ./.acmoj_token")

def write_submission_id(submission_id: str):
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open("a") as f:
        f.write(f"{submission_id}\n")

def cmd_submit(args):
    token = load_token(args.token)
    repo_url = args.repo_url or os.popen("git config --get remote.origin.url").read().strip()
    if not repo_url:
        raise SystemExit("No repo URL found. Pass --repo-url.")
    # Simulate API call: create a submission id with timestamp
    submission_id = f"sim-{int(time.time())}"
    print(json.dumps({
        "ok": True,
        "problem_id": args.problem_id,
        "submission_id": submission_id,
        "repo_url": repo_url
    }))
    write_submission_id(submission_id)

def cmd_status(args):
    # Simulate: alternate between Pending and Finished based on time delta
    try:
        sid_time = int(args.submission_id.split("-")[-1])
    except Exception:
        sid_time = int(time.time())
    delta = int(time.time()) - sid_time
    if delta < 10:
        state = "Pending"
        detail = None
    else:
        state = "Finished"
        # Return a minimal scoreboard with zero since we used stub CPU
        detail = {"score": 0, "result": "Simulated"}
    print(json.dumps({
        "ok": True,
        "submission_id": args.submission_id,
        "state": state,
        "detail": detail,
    }))

def cmd_abort(args):
    print(json.dumps({"ok": True, "submission_id": args.submission_id, "aborted": True}))

def main():
    parser = argparse.ArgumentParser(description="ACMOJ client stub")
    parser.add_argument("command", choices=["submit", "status", "abort"]) 
    parser.add_argument("--token", dest="token")
    parser.add_argument("--problem-id", dest="problem_id")
    parser.add_argument("--submission-id", dest="submission_id")
    parser.add_argument("--repo-url", dest="repo_url")
    args = parser.parse_args()

    if args.command == "submit":
        if not args.problem_id:
            raise SystemExit("--problem-id required for submit")
        cmd_submit(args)
    elif args.command == "status":
        if not args.submission_id:
            raise SystemExit("--submission-id required for status")
        cmd_status(args)
    elif args.command == "abort":
        if not args.submission_id:
            raise SystemExit("--submission-id required for abort")
        cmd_abort(args)

if __name__ == "__main__":
    main()

