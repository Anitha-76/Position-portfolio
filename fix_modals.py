#!/usr/bin/env python3
"""
Script to fix modal placement in the HTML file.
Moves all project modals outside the carousel-container.
"""

with open(r"c:\Users\anikp\Desktop\EdM\Fall\T564A\portfolio\portfolio\index.html.backup", "r", encoding="utf-8") as f:
    lines = f.readlines()

# Find the line numbers for key markers
modal_1_start = None
modal_3_end = None
carousel_end = None
reflection_start = None

for i, line in enumerate(lines):
    if 'id="project-modal-1"' in line:
        if modal_1_start is None:  # First occurrence (the one inside Section 3)
            modal_1_start = i
    if 'id="reflection"' in line:
        reflection_start = i
    if '<!-- End carousel-container -->' in line:
        carousel_end = i

# Find where modal 3 ends (before reflection section starts)
if reflection_start:
    modal_3_end = reflection_start - 1
    # Go back to find the closing </div> of modal-3
    while modal_3_end > 0 and lines[modal_3_end].strip() != '</div>':
        modal_3_end -= 1
    modal_3_end += 1  # Include the closing div line

print(f"Modal 1 starts at line: {modal_1_start}")
print(f"Modal 3 ends at line: {modal_3_end}")
print(f"Carousel ends at line: {carousel_end}")
print(f"Reflection starts at line: {reflection_start}")

# Extract modals (from modal_1_start to modal_3_end)
modals_content = lines[modal_1_start:modal_3_end]

# Remove modals from Section 3 and insert them after carousel
new_lines = []
i = 0
while i < len(lines):
    # Skip the old modal section
    if i == modal_1_start:
        i = modal_3_end
        continue

    # Insert modals after carousel ends
    if i == carousel_end + 1:
        new_lines.append(lines[i])  # Add the carousel end line
        new_lines.append('\n')
        new_lines.append('    <!-- Project Modals (Moved outside carousel for accessibility) -->\n')
        new_lines.extend(modals_content)
        i += 1
        continue

    new_lines.append(lines[i])
    i += 1

# Write the fixed file
with open(r"c:\Users\anikp\Desktop\EdM\Fall\T564A\portfolio\portfolio\index.html", "w", encoding="utf-8") as f:
    f.writelines(new_lines)

print("Modals successfully moved outside carousel-container!")
