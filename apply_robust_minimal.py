#!/usr/bin/env python3
"""
Systematically fix ALL shield files with a ROBUST JAVASCRIPT minimal mode.
This approach removes all fragile CSS hiding rules and replaces them with a runtime script
that intelligently identifies and hides non-essential elements while preserving the canvas.
"""

import re
import sys

# Minimal CSS for the button ONLY
BUTTON_CSS = '''<style id="minimal-mode-button">
#gui-toggle {
    position: fixed;
    bottom: 12px;
    right: 12px;
    z-index: 99999;
    padding: 6px 10px;
    background: rgba(8,8,12,0.85);
    border: 1px solid rgba(212,175,55,0.4);
    border-radius: 4px;
    color: #d4af37;
    font-family: monospace;
    font-size: 10px;
    cursor: pointer;
    opacity: 0.7;
    transition: opacity 0.2s;
}
#gui-toggle:hover { opacity: 1; }
/* Minimal class for body to flag state, but NO hiding rules here - JS handles it */
body.minimal { }
</style>'''

# Robust JS Logic
ROBUST_JS = '''<script id="minimal-mode-logic">
(function() {
    // 1. Detect Minimal Mode
    const isMinimal = new URLSearchParams(window.location.search).get('minimal') === '1';
    
    // 2. Setup Toggle Function
    window.toggleGUI = function() {
        const body = document.body;
        body.classList.toggle('minimal');
        
        // Update Button Text
        const btn = document.getElementById('gui-toggle');
        if (btn) btn.textContent = body.classList.contains('minimal') ? 'SHOW UI' : 'HIDE UI';
        
        // Robust Hiding Logic
        const isHidden = body.classList.contains('minimal');
        const children = document.body.children;
        
        for (let i = 0; i < children.length; i++) {
            const child = children[i];
            
            // SKIP: The Toggle Button itself
            if (child.id === 'gui-toggle') continue;
            
            // SKIP: The Canvas Container (by ID or if it contains canvas)
            // Also check specific IDs known in this project
            if (child.id === 'canvas-container' || 
                child.id === 'canvas-panel' || 
                child.id === 'container' || 
                child.tagName === 'CANVAS' ||
                child.querySelector('canvas')) {
                
                // Ensure it's visible if we are in minimal mode (fix any CSS side effects)
                if (isHidden) {
                    if (child.style.display === 'none') child.style.display = '';
                    child.style.visibility = 'visible';
                }
                continue;
            }
            
            // SKIP: Script/Style/Link tags to prevent breaking page logic
            if (child.tagName === 'SCRIPT' || child.tagName === 'STYLE' || child.tagName === 'LINK') continue;
            
            // HIDE/SHOW Everything Else
            if (isHidden) {
                // Store original display to restore later, if not already stored
                if (!child.dataset.originalDisplay && child.style.display !== 'none') {
                     child.dataset.originalDisplay = child.style.display;
                }
                child.style.display = 'none';
            } else {
                // Restore
                child.style.display = child.dataset.originalDisplay || '';
                // If clearing it results in none (from stylesheet) but it should be visible, clean deeper? 
                // Usually removing inline 'none' is enough to let stylesheet take over.
            }
        }
    };

    // 3. Initialize
    if (isMinimal) {
        // Wait for DOM
        const init = () => {
            document.body.classList.add('minimal');
            // Run toggle immediately to hide things
            window.toggleGUI(); 
            // Correct the toggle logic: toggleGUI filps the class, so if we add it first, toggle removes it.
            // Actually implementation above says: classList.toggle('minimal').
            // So if we start with minimal, toggleGUI will remove it.
            // Let's adjust: We want to SET state, not toggle.
            
            // RE-IMPLEMENTATION for init:
            const body = document.body;
            // Ensure class is there
            if (!body.classList.contains('minimal')) body.classList.add('minimal');
            
            const btn = document.getElementById('gui-toggle');
            if (btn) btn.textContent = 'SHOW UI';

            // Run the hiding loop directly
            const children = document.body.children;
            for (let i = 0; i < children.length; i++) {
                const child = children[i];
                if (child.id === 'gui-toggle') continue;
                if (child.id === 'canvas-container' || child.id === 'canvas-panel' || child.id === 'container' || child.tagName === 'CANVAS' || child.querySelector('canvas')) {
                    if (child.style.display === 'none') child.style.display = '';
                    child.style.visibility = 'visible';
                    continue;
                }
                if (child.tagName === 'SCRIPT' || child.tagName === 'STYLE' || child.tagName === 'LINK') continue;
                
                if (!child.dataset.originalDisplay && child.style.display !== 'none') {
                     child.dataset.originalDisplay = child.style.display;
                }
                child.style.display = 'none';
            }
        };

        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', init);
        } else {
            init();
        }
    }
    
    // 4. Keyboard Shortcut
    document.addEventListener('keydown', e => {
        if (e.key === 'h' || e.key === 'H') window.toggleGUI();
    });
})();
</script>'''

BUTTON_HTML = '<button id="gui-toggle" onclick="toggleGUI()">HIDE UI</button>'

def fix_file(filepath):
    print(f"Processing {filepath}...")
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"ERROR reading {filepath}: {e}")
        return False
    
    original = content
    
    # 1. CLEANUP: Remove old minimal mode CSS (several variations might exist)
    content = re.sub(r'<style id="minimal-mode">[\s\S]*?</style>', '', content)
    content = re.sub(r'<style id="minimal-mode-button">[\s\S]*?</style>', '', content)
    
    # 2. CLEANUP: Remove old scripts
    # Look for the previous scripts we added (toggleGUI etc)
    # Strategy: remove any script block that contains "toggleGUI" OR "minimal" logic
    # This is risky if legitimate code uses those vars, but for these specific files it should be safe "toggleGUI" is unique to our patch.
    # We will use a reasonably tight regex matching the script tag
    
    # Remove script block containing "toggleGUI" function definition specifically
    # Safer regex: look for <script that contains "function toggleGUI"
    content = re.sub(r'<script[^>]*>[\s\S]*?function\s+toggleGUI[\s\S]*?</script>', '', content)
    
    # Also look for IIFE with minimal mode logic "URLSearchParams" check combined with classList add
    content = re.sub(r'<script[^>]*>[\s\S]*?URLSearchParams[\s\S]*?classList\.add\(\'minimal\'\)[\s\S]*?</script>', '', content)
    
    # Remove script block containing "minimal-mode-logic" id if exists (from prev runs of this script)
    content = re.sub(r'<script id="minimal-mode-logic">[\s\S]*?</script>', '', content)
    
    # 3. CLEANUP: Remove old button
    content = re.sub(r'<button id="gui-toggle"[^>]*>.*?</button>', '', content)
    
    # 4. INJECT: New CSS and JS into Head
    # Find </head> and insert before it
    if '</head>' in content:
        content = content.replace('</head>', BUTTON_CSS + '\n' + ROBUST_JS + '\n</head>')
    else:
        print(f"WARNING: No </head> tag in {filepath}")
        return False

    # 5. INJECT: Button before </body>
    if '</body>' in content:
        content = content.replace('</body>', BUTTON_HTML + '\n</body>')
    else:
        print(f"WARNING: No </body> tag in {filepath}")
        return False
        
    # 6. Formatting cleanup
    content = re.sub(r'\n\s*\n\s*\n', '\n\n', content)
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"FIXED: {filepath}")
        return True
    else:
        print(f"NO CHANGE: {filepath}")
        return False

if __name__ == '__main__':
    count = 0
    for fp in sys.argv[1:]:
        if fix_file(fp):
            count += 1
    print(f"Total files updated: {count}")
