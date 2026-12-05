#!/bin/sh
# recording-memory does not create state files.
# setting-up-a-project writes them into <repo>/.cursor on first setup.
echo "recording-memory does not create these files. Run setting-up-a-project." >&2
exit 2
