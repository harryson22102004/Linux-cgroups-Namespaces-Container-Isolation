import argparse
import json
from .procfs import summarise

def main():
    parser = argparse.ArgumentParser(description="Read-only Linux process/cgroup inspector")
    parser.add_argument("--pid", default="self")
    args = parser.parse_args()
    print(json.dumps(summarise(args.pid), indent=2))

if __name__ == "__main__":
    main()
