import random
import json

# 10 UI Layout options
ui_layouts = [
    "Gaming Dark Theme", "Modern Light Gaming", "Neon Gaming Theme", 
    "Minimal Modern", "Dark Professional", "Warm Tone", 
    "Purple Elegant", "Green Natural", "Orange Vibrant", "Classic Business"
]

# 30 Color schemes
color_schemes = [
    {"name": "Sky Blue", "colors": ["#0ea5e9", "#0284c7", "#0369a1"]},
    {"name": "Deep Sea Blue", "colors": ["#1e40af", "#1d4ed8", "#2563eb"]},
    {"name": "Powder Blue", "colors": ["#60a5fa", "#93c5fd", "#dbeafe"]},
    {"name": "Indigo", "colors": ["#4338ca", "#4f46e5", "#6366f1"]},
    {"name": "Steel Blue", "colors": ["#475569", "#64748b", "#94a3b8"]},
    {"name": "Emerald Green", "colors": ["#059669", "#047857", "#065f46"]},
    {"name": "Mint Green", "colors": ["#10b981", "#34d399", "#6ee7b7"]},
    {"name": "Forest Green", "colors": ["#166534", "#15803d", "#16a34a"]},
    {"name": "Lime Green", "colors": ["#65a30d", "#84cc16", "#a3e635"]},
    {"name": "Teal", "colors": ["#0d9488", "#14b8a6", "#5eead4"]},
    {"name": "Cherry Red", "colors": ["#dc2626", "#ef4444", "#f87171"]},
    {"name": "Rose Red", "colors": ["#e11d48", "#f43f5e", "#fb7185"]},
    {"name": "Orange Red", "colors": ["#ea580c", "#f97316", "#fb923c"]},
    {"name": "Dark Red", "colors": ["#991b1b", "#b91c1c", "#dc2626"]},
    {"name": "Pink", "colors": ["#db2777", "#ec4899", "#f472b6"]},
    {"name": "Lavender", "colors": ["#8b5cf6", "#a855f7", "#c084fc"]},
    {"name": "Grape Purple", "colors": ["#7c3aed", "#8b5cf6", "#a78bfa"]},
    {"name": "Eggplant Purple", "colors": ["#581c87", "#6b21a8", "#7c2d12"]},
    {"name": "Light Purple", "colors": ["#c4b5fd", "#ddd6fe", "#ede9fe"]},
    {"name": "Deep Purple", "colors": ["#4c1d95", "#5b21b6", "#6d28d9"]},
    {"name": "Citrus Orange", "colors": ["#ea580c", "#f97316", "#fb923c"]},
    {"name": "Amber", "colors": ["#d97706", "#f59e0b", "#fbbf24"]},
    {"name": "Peach", "colors": ["#f97316", "#fb923c", "#fed7aa"]},
    {"name": "Deep Orange", "colors": ["#c2410c", "#dc2626", "#ea580c"]},
    {"name": "Light Orange", "colors": ["#fdba74", "#fed7aa", "#fef3c7"]},
    {"name": "Charcoal Gray", "colors": ["#374151", "#4b5563", "#6b7280"]},
    {"name": "Silver Gray", "colors": ["#9ca3af", "#d1d5db", "#e5e7eb"]},
    {"name": "Slate Gray", "colors": ["#334155", "#475569", "#64748b"]},
    {"name": "Warm Gray", "colors": ["#78716c", "#a8a29e", "#d6d3d1"]},
    {"name": "Cool Gray", "colors": ["#6b7280", "#9ca3af", "#d1d5db"]}
]

# Randomly select
selected_layout = random.choice(ui_layouts)
selected_scheme = random.choice(color_schemes)

design_config = {
    "layout": selected_layout,
    "color_scheme": selected_scheme
}

# Save selection
with open('design_config.json', 'w') as f:
    json.dump(design_config, f, indent=2)

print(f"Selected Layout: {selected_layout}")
print(f"Selected Color Scheme: {selected_scheme['name']} - {selected_scheme['colors']}")

# Generate CSS based on selection
css_variables = f"""
:root {{
    /* Primary Colors */
    --primary: {selected_scheme['colors'][0]};
    --primary-dark: {selected_scheme['colors'][1]};
    --primary-light: {selected_scheme['colors'][2]};
    
    /* Text Colors */
    --text-primary: {'#ffffff' if 'Dark' in selected_layout else '#1a202c'};
    --text-secondary: {'#a0aec0' if 'Dark' in selected_layout else '#4a5568'};
    
    /* Background Colors */
    --bg-primary: {'#1a202c' if 'Dark' in selected_layout else '#f7fafc'};
    --bg-secondary: {'#2d3748' if 'Dark' in selected_layout else '#ffffff'};
    
    /* Borders & Shadows */
    --border: {'#4a5568' if 'Dark' in selected_layout else '#e2e8f0'};
    --shadow: rgba(0, 0, 0, {'0.3' if 'Dark' in selected_layout else '0.1'});
}}
"""

print("\nGenerated CSS variables:")
print(css_variables)