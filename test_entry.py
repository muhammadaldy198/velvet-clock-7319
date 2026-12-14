#!/usr/bin/env python3
"""
Test suite for make.fun entry
"""
import os
import tempfile
from pathlib import Path
import subprocess
import sys

def test_entry_format():
    """Test that entry.txt meets gate requirements"""
    # Run main.py with temp output dir
    with tempfile.TemporaryDirectory() as tmpdir:
        env = os.environ.copy()
        env['MAKEFUN_OUTPUT_DIR'] = tmpdir
        
        result = subprocess.run(
            [sys.executable, 'main.py'],
            env=env,
            cwd=Path(__file__).parent,
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0, f"main.py failed: {result.stderr}"
        
        entry_path = Path(tmpdir) / 'entry.txt'
        assert entry_path.exists(), "entry.txt was not created"
        
        content = entry_path.read_text(encoding='utf-8')
        
        # Must end with newline
        assert content.endswith('\n'), "entry.txt must end with newline"
        
        # Remove trailing newline for validation
        line = content.rstrip('\n')
        
        # Must be single line
        assert '\n' not in line, "entry.txt must be single line"
        
        # Length check: 1-140 chars
        assert 1 <= len(line) <= 140, f"Line length {len(line)} not in range 1-140"
        
        # UTF-8 encoding verified by read_text above
        
        print(f"✓ Entry format valid")
        print(f"✓ Length: {len(line)} characters")
        print(f"✓ Content: {line}")
        
        return line

def test_exact_content():
    """Test exact expected content"""
    expected = "A goose wouldn't let me in my car. My insurance doesn't cover aggressive waterfowl."
    
    with tempfile.TemporaryDirectory() as tmpdir:
        env = os.environ.copy()
        env['MAKEFUN_OUTPUT_DIR'] = tmpdir
        
        result = subprocess.run(
            [sys.executable, 'main.py'],
            env=env,
            cwd=Path(__file__).parent,
            capture_output=True,
            text=True
        )
        
        entry_path = Path(tmpdir) / 'entry.txt'
        content = entry_path.read_text(encoding='utf-8').rstrip('\n')
        
        assert content == expected, f"Content mismatch:\nExpected: {expected}\nGot: {content}"
        
        print(f"✓ Exact content matches")

if __name__ == '__main__':
    print("Running tests...\n")
    try:
        test_entry_format()
        print()
        test_exact_content()
        print("\n✓ All tests passed!")
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        sys.exit(1)
