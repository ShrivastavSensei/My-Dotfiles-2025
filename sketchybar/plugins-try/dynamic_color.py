#!/usr/bin/env python3

# Requires 'Pillow' (pip3 install Pillow)
# This script finds the current wallpaper, samples the dominant color, 
# and outputs it in the ARGB hex format SketchyBar needs.

import subprocess
import os
import sys
from PIL import Image

# 1. GET CURRENT WALLPAPER PATH FROM MACOS SQLITE DB
def get_wallpaper_path():
    # Path to the preferences database on macOS
    db_path = os.path.expanduser("~/Library/Application Support/Dock/desktoppicture.db")
    
    # Check if DB exists and is accessible
    if not os.path.exists(db_path):
        return None

    # SQLite query to find the current desktop image path
    try:
        command = [
            'sqlite3',
            db_path,
            "SELECT path FROM data ORDER BY rowid DESC LIMIT 1;"
        ]
        
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        path = result.stdout.strip()
        
        if path and os.path.exists(path):
            return path
        
    except subprocess.CalledProcessError:
        pass
    except Exception:
        pass
    
    return None

# 2. SAMPLE DOMINANT COLOR
def get_dominant_color(image_path):
    try:
        # Open and resize the image for faster processing
        img = Image.open(image_path)
        img = img.resize((16, 16)) 
        
        # Get the most common colors (palette)
        palette = img.getcolors(img.size[0] * img.size[1])
        
        # Sort palette by count (most frequent first)
        sorted_palette = sorted(palette, key=lambda x: x[0], reverse=True)
        
        # Get the RGB tuple of the most dominant color
        r, g, b = sorted_palette[0][1]

        # Convert RGB to a single 6-digit hex string
        hex_color = f"{r:02x}{g:02x}{b:02x}"
        return hex_color
    except Exception:
        # Fallback to a default color if image reading fails
        return "7EAAFF" 

# 3. MAIN EXECUTION
if __name__ == "__main__":
    wallpaper_path = get_wallpaper_path()
    
    if wallpaper_path:
        # Get the 6-digit hex color (RRGGBB)
        rgb_hex = get_dominant_color(wallpaper_path)
        
        # Output the required SketchyBar variable update command
        # This will set the ACCENT_COLOR variable to 0xFFRRGGBB (100% opaque)
        accent_color = f"0xff{rgb_hex}"
        print(f"ACCENT_COLOR={accent_color}")
        
    else:
        # Output a fallback color if the path couldn't be found
        print("ACCENT_COLOR=0xff7EAAFF")
