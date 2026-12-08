#!/usr/bin/env python3
import argparse, json, sys
from python.apify_suite import ACTORS, ApifyEcommerceClient

def main() -> None:
    p = argparse.ArgumentParser(description="Run any JiStudio zero-proxy Apify Actor from CLI")
    p.add_argument("marketplace", choices=sorted(ACTORS.keys()))
    p.add_argument("--input", required=True, help="JSON string input for the Actor")
    p.add_argument("--memory", type=int, default=256)
    args = p.parse_args()
    client = ApifyEcommerceClient()
    rows = client.run(args.marketplace, json.loads(args.input), memory_mb=args.memory)
    json.dump(rows, sys.stdout, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    main()
