#!/usr/bin/env bash
# Tell a new session which editing passes are open. Reads the "Open editing
# passes" section of STATUS.md and the local edit-start-NN tags; changes
# nothing.
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0

listed=$(sed -n '/^## Open editing passes/,/^## Pass history/p' STATUS.md \
  2>/dev/null | grep '^- ' | grep -v '(none)')
tags=$(git tag -l 'edit-start-*' 2>/dev/null)

if [ -n "$listed$tags" ]; then
  echo "Open editing passes. A fix requested without a file name refers to"
  echo "these chapters first. Close a pass with /edit-done NN."
  [ -n "$listed" ] && echo "$listed"
  [ -n "$tags" ] && echo "Local tags:" $tags
fi
exit 0
