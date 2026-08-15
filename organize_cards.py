import argparse
from pathlib import Path
import shutil
import sys

SUIT_MAP = {
  'club': 'clubs',
  'diamond': 'diamonds',
  'heart': 'hearts',
  'spade': 'spades'
}

RANK_MAP = {
  'A': 'ace',
  'J': 'jack',
  'Q': 'queen',
  'K': 'king',
  **{str(i): f"{i:02d}" for i in range(2, 11)}
}

def parse_args():
  parser = argparse.ArgumentParser(
    description="Rename and restructure playing card images into a unified directory."
  )
  parser.add_argument(
    '-s', '--source',
    type=Path,
    default=Path.cwd(),
    help="Directory containing the suit folders (default: current directory)"
  )
  parser.add_argument(
    '-o', '--output',
    type=Path,
    default=None,
    help="Target output directory (default: <source>/cards)"
  )
  parser.add_argument(
    '--dry-run',
    action='store_true',
    help="Preview changes without moving any files"
  )
  return parser.parse_args()

def organize_cards(source_dir: Path, output_dir: Path, dry_run: bool = False):
  if not source_dir.exists():
    print(f"Error: Source directory '{source_dir}' does not exist.", file=sys.stderr)
    sys.exit(1)
  
  if not dry_run:
    output_dir.mkdir(parents=True, exist_ok=True)
  
  moved_count = 0

  for folder_name, suit_name in SUIT_MAP.items():
    suit_dir = source_dir / folder_name

    if not suit_dir.is_dir():
      continue

    for file_path in suit_dir.glob('*.png'):
      raw_rank = file_path.name.split(' ')[0]
      normalized_rank = RANK_MAP.get(raw_rank, raw_rank.lower())

      new_filename = f"{suit_name}_{normalized_rank}.png"
      new_path = output_dir / new_filename

      if dry_run:
        print(f"Moved: {folder_name}/{file_path.name} -> {new_path.name}")

      moved_count += 1
  
    if not dry_run:
      try:
        suit_dir.rmdir()
      except OSError:
        pass
  
  status = "Dry run completed." if dry_run else "Restructuring complete!"
  print(f"\n{status} Processed {moved_count} file(s).")

def main():
  args = parse_args()
  output_dir = args.output if args.output else args.source / 'cards'
  organize_cards(args.source, output_dir, args.dry_run)

if __name__ == '__main__':
  main()