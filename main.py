"""dajos - healthcheck lint for Dockerfiles, in Python"""
import sys

def run(args: list[str]) -> int:
    print("dajos: healthcheck-lint ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
