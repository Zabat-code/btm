# Minimum guisupport.rpy maintained by renpy-mcp's scaffold-health
# repair. The original SDK template included a launcher-only
# `gui7` import at init 100 that crashed standalone builds. The
# `scale()` helper at init -100 is kept because gui.rpy depends
# on it.
init -100 python in gui:

    def scale(n):
        return int(n)
