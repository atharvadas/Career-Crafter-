import re

with open('c:/Eng. Study/Ideathon/Career Crafter/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update :root variables
root_replacement = '''
:root {
  --ink: #FFFFFF;
  --ink2: #FAFAF8;
  --cream: #05050A;
  --white: rgba(255, 255, 255, 0.03);
  --accent: #7B6FF0;
  --accent2: #9b8bfc;
  --green: #2ecc8a;
  --green-light: rgba(46, 204, 138, 0.15);
  --border: rgba(255, 255, 255, 0.1);
  --muted: rgba(255, 255, 255, 0.55);
  --card: rgba(255, 255, 255, 0.03);
  --section-bg: transparent;
}
'''
content = re.sub(r':root\s*\{[^}]+\}', root_replacement.strip(), content)

# 2. Make body background transparent
content = content.replace('background:var(--cream)', 'background:transparent')
content = content.replace('background:rgba(250,250,248,0.92)', 'background:rgba(5,5,10,0.85)') # nav background

# 3. Fix nav text and backgrounds
content = content.replace('background:#F0F0F8', 'background:rgba(255,255,255,0.1)')
content = content.replace('background:#fff', 'background:var(--card)')
content = content.replace('background: #fff', 'background:var(--card)')
content = content.replace('color:#374151', 'color:var(--ink2)') # testi text
content = content.replace('border-bottom:1px solid var(--border)', 'border-bottom:1px solid rgba(255,255,255,0.05)')

# 4. Remove tubes from hero and put in body
content = re.sub(r'  <!-- Interactive Tubes Canvas -->\n  <canvas id="tubes-canvas" style="position: absolute; inset: 0; width: 100%; height: 100%; z-index: 0; touch-action: none;"></canvas>\n', '', content)

body_canvas = '''<body>
<!-- Interactive Tubes Canvas (Full Page) -->
<canvas id="tubes-canvas" style="position: fixed; top: 0; left: 0; width: 100vw; height: 100vh; z-index: -1; touch-action: none; pointer-events: none;"></canvas>
'''
content = content.replace('<body>', body_canvas)

# 5. Fix hero event listener to document body
content = content.replace("const heroSection = document.getElementById('hero');", "const heroSection = document.body;")

with open('c:/Eng. Study/Ideathon/Career Crafter/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Updated index.html')
