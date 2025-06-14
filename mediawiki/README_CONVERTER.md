# MediaWiki to Markdown Converter

This Python script converts MediaWiki markup files to clean Markdown format, automatically removing user notes, discussion comments, and MediaWiki-specific templates.

## Features

- **Converts MediaWiki syntax to Markdown**:
  - Headings (`== Title ==` → `## Title`)
  - Links (`[[Page|Text]]` → `[Text](Page)`)
  - Text formatting (`'''bold'''` → `**bold**`, `''italic''` → `*italic*`)
  - Lists (numbered and bulleted)
  - Code blocks and inline code

- **Removes unwanted content**:
  - User signatures and timestamps
  - Discussion comments and user talk references
  - MediaWiki templates (`{{Template}}`)
  - Categories and redirects
  - Special markup (`__NOTOC__`, etc.)

- **Recursive directory processing**:
  - Processes subdirectories by default
  - Preserves directory structure in output
  - Optional non-recursive mode for root-only processing

- **Cleans up formatting**:
  - Removes excessive whitespace
  - Normalizes line endings
  - Preserves document structure

## Usage

### Basic Usage
```bash
# Convert all .mediawiki files recursively from current directory to ./markdown/
python3 mediawiki_to_markdown.py

# Convert specific directories (recursive by default)
python3 mediawiki_to_markdown.py /path/to/wiki /path/to/output

# Preview what would be converted (dry run)
python3 mediawiki_to_markdown.py --dry-run
```

### Advanced Usage
```bash
# Convert specific directory with custom output (preserves subdirectory structure)
python3 mediawiki_to_markdown.py ./wiki-files ./docs

# Only process files in root directory (no subdirectories)
python3 mediawiki_to_markdown.py ./wiki-files ./docs --no-recursive

# Dry run to see what files would be processed recursively
python3 mediawiki_to_markdown.py --dry-run --recursive

# Explicit recursive mode (default behavior)
python3 mediawiki_to_markdown.py ./wiki ./output --recursive
```

## Example

**Input MediaWiki file:**
```mediawiki
== Getting Started ==

* [[Dev Getting Started|Getting started]]
* [[Beginning dev checklist]]

Some discussion by [[User:SomeUser|SomeUser]] 14:32, 15 June 2023 (UTC)

{{Cleanup|text=This needs updating}}

=== Installation ===

The '''Dreamwidth''' code runs on ''Unix'' systems.

<source lang="bash">
$LJHOME/bin/checkconfig.pl
</source>

[[Category: Development]]
```

**Output Markdown:**
```markdown
## Getting Started

- [Getting started](Dev Getting Started)
- [Beginning dev checklist](Beginning dev checklist)

### Installation

The **Dreamwidth** code runs on *Unix* systems.

```bash
$LJHOME/bin/checkconfig.pl
```
```

## Requirements

- Python 3.6+
- No external dependencies required

## File Structure

- `mediawiki_to_markdown.py` - Main conversion script
- `demo_conversion.py` - Demo script showing usage
- `README_CONVERTER.md` - This documentation

## What Gets Removed

The script automatically removes:

1. **User signatures and timestamps**:
   - `[[User:Username|Username]] 14:32, 15 June 2023 (UTC)`
   - `--[[User:Username|Username]]`

2. **Discussion content**:
   - Lines starting with `:` (discussion replies)
   - User talk references
   - Comment threads

3. **MediaWiki templates**:
   - `{{Template|content}}`
   - `{{Cleanup|...}}`
   - `{{MoreInfo}}`

4. **Categories and special markup**:
   - `[[Category: ...]]`
   - `#REDIRECT [[...]]`
   - `__NOTOC__`, `__TOC__`

## Testing

Run the demo to see the converter in action:

```bash
python3 demo_conversion.py
```

This will show before/after examples and demonstrate the cleaning capabilities.

## Notes

- The script preserves the structure and important content while removing noise
- Links are converted to Markdown format but may need manual adjustment for final publishing
- Complex MediaWiki markup may require manual review after conversion
- Always review the output before using in production