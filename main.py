import sys
import json

def calculate_imbalance(data: str) -> dict:
    """
    Parses space-separated integers, routes them to 4 buckets via modulo 4,
    and calculates load distribution, spread, and busiest shards.
    """
    try:
        parts = data.split()
        if not parts:
            sys.exit(2)
        
        counts = [0] * 4
        for val in parts:
            num = int(val)
            counts[num % 4] += 1
            
        spread = max(counts) - min(counts)
        max_val = max(counts)
        hot = [i for i, count in enumerate(counts) if count == max_val]
        
        return {
            "loads": counts,
            "spread": spread,
            "hot": sorted(hot)
        }
    except ValueError:
        sys.exit(2)

def main():
    """Reads stdin, processes data, and outputs JSON."""
    try:
        input_data = sys.stdin.read()
        if not input_data.strip():
            sys.exit(2)
        
        result = calculate_imbalance(input_data)
        print(json.dumps(result))
    except EOFError:
        sys.exit(2)

if __name__ == "__main__":
    main()
