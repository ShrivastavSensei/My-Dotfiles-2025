    #!/bin/bash

    # $1 contains the FOCUSED_WORKSPACE variable passed from the event handler

    # Default to '1' if the variable is somehow empty
    FOCUSED_WORKSPACE="${1:-1}"

    # 1. Hide the background (de-highlight) for ALL workspace items
    sketchybar --set /aerospace.workspace\..*/ background.drawing=off

    # 2. Highlight the specific item matching the focused workspace ID
    sketchybar --set aerospace.workspace."$FOCUSED_WORKSPACE" background.drawing=on
    
