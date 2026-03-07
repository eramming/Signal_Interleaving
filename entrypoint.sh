#!/bin/sh

# Ensures the script exits if:
# -e any subcommand within it fails
# -u any variable is unset
set -eu


# exec makes sure a subshell isn't created. Instead, what we exec takes over this process.
exec python src/main.py "$@"