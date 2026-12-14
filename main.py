#!/usr/bin/env python3
"""
Make.fun entry: The Funniest One-Line Excuse for Being Late
Bounty: u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9
"""
import os
from pathlib import Path

def main():
    # Final winner after polish: variant F
    # "wouldn't let me" creates funnier power dynamic than "blocked"
    # 86 chars, perfect deadpan escalation
    excuse = "A goose wouldn't let me in my car. My insurance doesn't cover aggressive waterfowl."
    
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    output_path = Path(output_dir) / 'entry.txt'
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(excuse + '\n')
    
    print(f"Written to {output_path}: {excuse}")

if __name__ == '__main__':
    main()
