import matplotlib.pyplot as plt

# Create flowchart style diagram
fig, ax = plt.subplots(figsize=(10, 6))

# Elements positions
positions = {
    "Patients (Mobile/Web App)": (0.1, 0.7),
    "Doctors (App)": (0.1, 0.3),
    "Admin/Staff (Dashboard)": (0.1, 0.5),
    "Frontend (React.js)": (0.4, 0.5),
    "Backend (Node.js + Express)": (0.7, 0.5),
    "Database (MySQL)": (0.9, 0.5),
}

# Draw nodes
for label, (x, y) in positions.items():
    ax.text(x, y, label, ha='center', va='center',
            bbox=dict(boxstyle="round,pad=0.5", fc="lightblue", ec="black", lw=1))

# Draw arrows
arrows = [
    ("Patients (Mobile/Web App)", "Frontend (React.js)"),
    ("Doctors (App)", "Frontend (React.js)"),
    ("Admin/Staff (Dashboard)", "Frontend (React.js)"),
    ("Frontend (React.js)", "Backend (Node.js + Express)"),
    ("Backend (Node.js + Express)", "Database (MySQL)"),
    ("Database (MySQL)", "Backend (Node.js + Express)"),
    ("Backend (Node.js + Express)", "Frontend (React.js)"),
]

for start, end in arrows:
    x1, y1 = positions[start]
    x2, y2 = positions[end]
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", lw=1.5))

# Style
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
plt.title("Hospital Token & Doctor Availability System - Architecture Diagram", fontsize=14)

# Save diagram
diagram_path = "/mnt/data/Hospital_App_Architecture.png"
plt.savefig(diagram_path, bbox_inches="tight")
plt.close()

diagram_path
