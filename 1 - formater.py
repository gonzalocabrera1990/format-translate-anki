#Format a file
#from
# --movie
# sentense
# sentense, etc
# to
# movie - sentense
# movie - sentense


input_file = " " #set de input file.txt
output_file = " " #set de output file.txt

with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

movie = None
final_line = []

for line in lines:
    line = line.strip()
    if not line:
        continue
    if line.startswith("--"):  # New movie line
        movie = line.replace("--", "").strip()
    else:  # Movie sentenses
        if movie:
            final_line.append(f"{movie} - {line}")

# Save the new file
with open(output_file, "w", encoding="utf-8") as f:
    f.write("\n".join(final_line))

print("✅ Success format.")
