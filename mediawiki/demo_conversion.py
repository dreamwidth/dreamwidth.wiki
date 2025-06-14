#!/usr/bin/env python3
"""
Demo script to show MediaWiki to Markdown conversion
"""

import subprocess
import sys
from pathlib import Path

def run_demo():
    """Run a demo conversion on some sample files."""
    
    print("=== MediaWiki to Markdown Converter Demo ===\n")
    
    # Show what files we'll convert
    print("📋 Sample files to convert:")
    sample_files = ['Development.mediawiki', 'Programming-Guidelines.mediawiki', 'Home.mediawiki']
    
    for file in sample_files:
        if Path(file).exists():
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} (not found)")
    
    print("\n🔄 Running conversion...")
    
    # Run the conversion
    try:
        result = subprocess.run([
            'python3', 'mediawiki_to_markdown.py', 
            'test_sample', 'demo_output'
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Conversion completed successfully!")
            print(result.stdout)
        else:
            print("❌ Conversion failed:")
            print(result.stderr)
            return False
            
    except FileNotFoundError:
        print("❌ Python3 not found or script missing")
        return False
    
    # Show some results
    output_dir = Path('demo_output')
    if output_dir.exists():
        print("📁 Generated files:")
        for md_file in output_dir.glob('*.md'):
            print(f"  📄 {md_file.name}")
            
            # Show a preview of the first few lines
            try:
                with open(md_file, 'r') as f:
                    lines = f.readlines()[:5]
                    print("     Preview:")
                    for line in lines:
                        print(f"     {line.rstrip()}")
                    if len(lines) == 5:
                        print("     ...")
                    print()
            except Exception as e:
                print(f"     Error reading file: {e}")
    
    return True

if __name__ == '__main__':
    run_demo()