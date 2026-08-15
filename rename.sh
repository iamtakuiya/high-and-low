counter=1
for file in *of\ *.png; do
  # Extract suit name in lowercase
  suit=$(echo "$file" | awk '{print $3}' | sed 's/.png//' | tr 'A-Z' 'a-z')
  # Create new filename
  printf -v newname "%s%02d.png" "$suit" "$counter"
  # Rename the file
  mv "$file" "$newname"
  ((counter++))
done