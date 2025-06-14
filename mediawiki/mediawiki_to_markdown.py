#!/usr/bin/env python3
"""
MediaWiki to Markdown Converter

This script converts MediaWiki markup files to Markdown format while cleaning up
user notes, discussion comments, and other MediaWiki-specific content.

Usage:
    python mediawiki_to_markdown.py [input_dir] [output_dir]
    
    If no arguments provided, converts all .mediawiki files in current directory
    to markdown files in ./markdown/ subdirectory.
"""

import os
import re
import sys
import argparse
from pathlib import Path
from typing import List, Tuple


class MediaWikiToMarkdown:
    """Converts MediaWiki markup to Markdown format."""
    
    def __init__(self):
        # Patterns for user notes and comments to remove
        self.user_note_patterns = [
            # User signatures: [[User:Username|Username]] timestamp
            r'\[\[User:[^\]]+\|[^\]]+\]\]\s*\d{2}:\d{2},?\s*\d{1,2}\s+\w+\s+\d{4}\s*\([^)]*\)',
            # User talk pages: [[User talk:Username|talk]]
            r'\[\[User talk:[^\]]+\|talk\]\]',
            # Plain user signatures: --[[User:Username|Username]]
            r'--\s*\[\[User:[^\]]+\|[^\]]+\]\]',
            # Timestamp patterns
            r'\d{2}:\d{2},?\s*\d{1,2}\s+\w+\s+\d{4}\s*\([^)]*\)',
            # Comments starting with user mentions
            r'^[:\s]*\[\[User:[^\]]+.*$',
            # Lines that are just user discussions (starting with :, *, etc. and containing User:)
            r'^[:\s*#]*[^:\n]*\[\[User:[^\]]+.*$',
        ]
        
        # MediaWiki templates and special markup to remove
        self.template_patterns = [
            # {{Template|content}}
            r'\{\{[^}]+\}\}',
            # Categories
            r'\[\[Category:[^\]]+\]\]',
            # Redirects
            r'#REDIRECT\s*\[\[[^\]]+\]\]',
            # Special markup
            r'__NOTOC__',
            r'__TOC__',
            r'__FORCETOC__',
        ]
    
    def remove_user_notes(self, content: str) -> str:
        """Remove user notes, signatures, and discussion comments."""
        lines = content.split('\n')
        cleaned_lines = []
        in_discussion_block = False
        
        for line in lines:
            # Check if line contains user notes/discussions
            is_user_note = False
            
            # Check for discussion patterns
            for pattern in self.user_note_patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    is_user_note = True
                    in_discussion_block = True
                    break
            
            # Check if line starts with discussion markers and we're in a discussion block
            if in_discussion_block and (line.startswith(':') or line.startswith('*') or line.strip() == ''):
                # Continue removing lines until we get back to main content
                if line.strip() != '' and not line.startswith(':') and not line.startswith('*'):
                    in_discussion_block = False
                else:
                    is_user_note = True
            
            # Reset discussion block on empty lines followed by non-discussion content
            if line.strip() == '':
                in_discussion_block = False
            
            # Skip user note lines but keep other content
            if not is_user_note:
                cleaned_lines.append(line)
        
        return '\n'.join(cleaned_lines)
    
    def remove_templates(self, content: str) -> str:
        """Remove MediaWiki templates and special markup."""
        for pattern in self.template_patterns:
            content = re.sub(pattern, '', content, flags=re.IGNORECASE | re.MULTILINE)
        return content
    
    def convert_headings(self, content: str) -> str:
        """Convert MediaWiki headings to Markdown."""
        # Convert == Heading == to ## Heading
        content = re.sub(r'^={6}\s*(.+?)\s*={6}$', r'###### \1', content, flags=re.MULTILINE)
        content = re.sub(r'^={5}\s*(.+?)\s*={5}$', r'##### \1', content, flags=re.MULTILINE)
        content = re.sub(r'^={4}\s*(.+?)\s*={4}$', r'#### \1', content, flags=re.MULTILINE)
        content = re.sub(r'^={3}\s*(.+?)\s*={3}$', r'### \1', content, flags=re.MULTILINE)
        content = re.sub(r'^={2}\s*(.+?)\s*={2}$', r'## \1', content, flags=re.MULTILINE)
        content = re.sub(r'^=\s*(.+?)\s*=$', r'# \1', content, flags=re.MULTILINE)
        return content
    
    def convert_links(self, content: str) -> str:
        """Convert MediaWiki links to Markdown."""
        # External links first: [http://example.com Display Text] -> [Display Text](http://example.com)
        content = re.sub(r'\[([a-zA-Z][a-zA-Z0-9+.-]*://[^ \]]+)\s+([^\]]+)\]', r'[\2](\1)', content)
        
        # Plain external links: [http://example.com] -> <http://example.com>
        content = re.sub(r'\[([a-zA-Z][a-zA-Z0-9+.-]*://[^ \]]+)\]', r'<\1>', content)
        
        # Internal links with display text: [[Page|Display Text]] -> [Display Text](Page)
        content = re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', r'[\2](\1)', content)
        
        # Simple internal links: [[Page]] -> [Page](Page)
        content = re.sub(r'\[\[([^\]]+)\]\]', r'[\1](\1)', content)
        
        return content
    
    def convert_formatting(self, content: str) -> str:
        """Convert MediaWiki text formatting to Markdown."""
        # Bold: '''text''' -> **text**
        content = re.sub(r"'''([^']+)'''", r'**\1**', content)
        
        # Italic: ''text'' -> *text*
        content = re.sub(r"''([^']+)''", r'*\1*', content)
        
        # Code: <code>text</code> -> `text`
        content = re.sub(r'<code>([^<]+)</code>', r'`\1`', content)
        
        # Pre-formatted blocks: <source lang="...">...</source> -> ```language\n...\n```
        def replace_source_block(match):
            lang = match.group(1) if match.group(1) else ''
            code = match.group(2).strip()
            return f'```{lang}\n{code}\n```'
        
        content = re.sub(r'<source(?:\s+lang="([^"]*)")?>([^<]+)</source>', 
                        replace_source_block, content, flags=re.DOTALL | re.IGNORECASE)
        
        # Handle <pre> blocks
        content = re.sub(r'<pre>([^<]+)</pre>', r'```\n\1\n```', content, flags=re.DOTALL)
        
        return content
    
    def convert_lists(self, content: str) -> str:
        """Convert MediaWiki lists to Markdown."""
        lines = content.split('\n')
        converted_lines = []
        
        for line in lines:
            # Numbered lists: # item -> 1. item
            if re.match(r'^#+\s', line):
                level = len(re.match(r'^#+', line).group(0))
                indent = '  ' * (level - 1)
                text = re.sub(r'^#+\s*', '', line)
                converted_lines.append(f'{indent}1. {text}')
            # Bulleted lists: * item -> - item  
            elif re.match(r'^\*+\s', line):
                level = len(re.match(r'^\*+', line).group(0))
                indent = '  ' * (level - 1)
                text = re.sub(r'^\*+\s*', '', line)
                converted_lines.append(f'{indent}- {text}')
            # Definition lists: : item -> (convert to regular text for simplicity)
            elif re.match(r'^:+\s', line):
                text = re.sub(r'^:+\s*', '', line)
                converted_lines.append(f'  {text}')
            else:
                converted_lines.append(line)
        
        return '\n'.join(converted_lines)
    
    def clean_whitespace(self, content: str) -> str:
        """Clean up excessive whitespace and empty lines."""
        # Remove multiple consecutive empty lines
        content = re.sub(r'\n\s*\n\s*\n', '\n\n', content)
        
        # Remove trailing whitespace from lines
        content = re.sub(r'[ \t]+$', '', content, flags=re.MULTILINE)
        
        # Remove leading/trailing whitespace from entire content
        content = content.strip()
        
        return content
    
    def convert_file(self, input_file: Path, output_file: Path) -> bool:
        """Convert a single MediaWiki file to Markdown."""
        try:
            # Read input file
            with open(input_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Apply conversions in order
            content = self.remove_user_notes(content)
            content = self.remove_templates(content)
            content = self.convert_headings(content)
            content = self.convert_links(content)
            content = self.convert_formatting(content)
            content = self.convert_lists(content)
            content = self.clean_whitespace(content)
            
            # Write output file
            output_file.parent.mkdir(parents=True, exist_ok=True)
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(content)
            
            return True
            
        except Exception as e:
            print(f"Error converting {input_file}: {e}")
            return False
    
    def convert_directory(self, input_dir: Path, output_dir: Path, recursive: bool = True) -> Tuple[int, int]:
        """Convert all MediaWiki files in a directory (and subdirectories if recursive)."""
        input_dir = Path(input_dir)
        output_dir = Path(output_dir)
        
        if not input_dir.exists():
            raise FileNotFoundError(f"Input directory not found: {input_dir}")
        
        # Find all .mediawiki files (recursively or not)
        if recursive:
            mediawiki_files = list(input_dir.rglob('*.mediawiki'))
        else:
            mediawiki_files = list(input_dir.glob('*.mediawiki'))
        
        if not mediawiki_files:
            search_type = "recursively" if recursive else ""
            print(f"No .mediawiki files found {search_type} in {input_dir}")
            return 0, 0
        
        print(f"Found {len(mediawiki_files)} MediaWiki files to convert...")
        
        success_count = 0
        error_count = 0
        
        for input_file in mediawiki_files:
            # Calculate relative path from input_dir to preserve directory structure
            try:
                relative_path = input_file.relative_to(input_dir)
            except ValueError:
                # If file is not relative to input_dir, just use the filename
                relative_path = input_file.name
            
            # Create output path by replacing .mediawiki with .md and preserving directory structure
            output_relative_path = relative_path.with_suffix('.md')
            output_file = output_dir / output_relative_path
            
            # Show relative path in conversion message
            if relative_path.parent != Path('.'):
                display_path = f"{relative_path.parent}/{relative_path.name}"
                output_display_path = f"{output_relative_path.parent}/{output_relative_path.name}"
            else:
                display_path = relative_path.name
                output_display_path = output_relative_path.name
            
            print(f"Converting: {display_path} -> {output_display_path}")
            
            if self.convert_file(input_file, output_file):
                success_count += 1
            else:
                error_count += 1
        
        return success_count, error_count


def main():
    """Main function to handle command line arguments and run conversion."""
    parser = argparse.ArgumentParser(
        description='Convert MediaWiki files to Markdown format',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python mediawiki_to_markdown.py
  python mediawiki_to_markdown.py /path/to/wiki /path/to/output
  python mediawiki_to_markdown.py --no-recursive
  python mediawiki_to_markdown.py --dry-run --recursive
        """
    )
    
    parser.add_argument('input_dir', nargs='?', default='.',
                       help='Input directory containing .mediawiki files (default: current directory)')
    parser.add_argument('output_dir', nargs='?', default='./markdown',
                       help='Output directory for .md files (default: ./markdown)')
    parser.add_argument('--recursive', action='store_true', default=True,
                       help='Process subdirectories recursively (default: enabled)')
    parser.add_argument('--no-recursive', action='store_false', dest='recursive',
                       help='Only process files in the input directory (no subdirectories)')
    parser.add_argument('--dry-run', action='store_true',
                       help='Show what would be converted without actually converting')
    
    args = parser.parse_args()
    
    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)
    
    print(f"Input directory: {input_dir.absolute()}")
    print(f"Output directory: {output_dir.absolute()}")
    print(f"Recursive mode: {'enabled' if args.recursive else 'disabled'}")
    
    if args.dry_run:
        # Find files for dry run
        if args.recursive:
            mediawiki_files = list(input_dir.rglob('*.mediawiki'))
        else:
            mediawiki_files = list(input_dir.glob('*.mediawiki'))
        
        search_type = "recursively" if args.recursive else ""
        print(f"\nDry run: Found {len(mediawiki_files)} files to convert {search_type}:")
        
        for file in mediawiki_files:
            try:
                relative_path = file.relative_to(input_dir)
            except ValueError:
                relative_path = file.name
            
            output_relative_path = relative_path.with_suffix('.md')
            
            if relative_path.parent != Path('.'):
                display_input = f"{relative_path.parent}/{relative_path.name}"
                display_output = f"{output_relative_path.parent}/{output_relative_path.name}"
            else:
                display_input = relative_path.name
                display_output = output_relative_path.name
            
            print(f"  {display_input} -> {display_output}")
        return
    
    # Convert files
    converter = MediaWikiToMarkdown()
    
    try:
        success_count, error_count = converter.convert_directory(input_dir, output_dir, recursive=args.recursive)
        
        print(f"\nConversion complete!")
        print(f"Successfully converted: {success_count} files")
        if error_count > 0:
            print(f"Errors: {error_count} files")
        print(f"Output saved to: {output_dir.absolute()}")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()