import sys
import argparse
import json

def parse_env_keys(filepath):
    """Parses an .env file and returns a set of keys."""
    keys = set()
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                # Ignore empty lines and comments
                if not line or line.startswith('#'):
                    continue
                # Handle potential 'export KEY=VALUE' format
                if line.startswith('export '):
                    line = line[7:].strip()
                
                if '=' in line:
                    key = line.split('=', 1)[0].strip()
                    if key:
                        keys.add(key)
    except FileNotFoundError:
        return None
    return keys

def main():
    parser = argparse.ArgumentParser(description="Compare key names between two .env files.")
    parser.add_argument("left", help="Path to the first .env file (e.g., .env)")
    parser.add_argument("right", help="Path to the second .env file (e.g., .env.example)")
    parser.add_argument("--json", action="store_true", help="Output results in JSON format")
    
    args = parser.parse_args()

    left_keys = parse_env_keys(args.left)
    right_keys = parse_env_keys(args.right)

    if left_keys is None or right_keys is None:
        sys.exit(2)

    only_left = sorted(list(left_keys - right_keys))
    only_right = sorted(list(right_keys - left_keys))
    shared_count = len(left_keys & right_keys)

    result = {
        "only_in_left": only_left,
        "only_in_right": only_right,
        "shared_count": shared_count
    }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if only_left:
            print(f"Keys only in {args.left}:")
            for k in only_left:
                print(f"  - {k}")
        else:
            print(f"No keys unique to {args.left}")

        if only_right:
            print(f"Keys only in {args.right}:")
            for k in only_right:
                print(f"  - {k}")
        else:
            print(f"No keys unique to {args.right}")

        print(f"Shared keys count: {shared_count}")

    if only_left or only_right:
        sys.exit(1)
    else:
        sys.exit(0)

if __name__ == "__main__":
    main()
