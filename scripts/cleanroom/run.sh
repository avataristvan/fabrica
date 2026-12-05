#!/bin/sh
# Start the Fabrica clean-room container: a stranger's machine with Claude Code,
# Python 3 and git, nothing from this host. Its home directory (login, plugin
# state, the clone, demo/) lives in the named volume below and survives restarts.
#   scripts/cleanroom/run.sh          build the image if needed, then open a shell
#   docker volume rm fabrica-cleanroom-home   forget everything (login included)
set -e
here=$(cd "$(dirname "$0")" && pwd)
docker image inspect fabrica-cleanroom >/dev/null 2>&1 || docker build -t fabrica-cleanroom "$here"
exec docker run -it --rm --hostname cleanroom \
  -v fabrica-cleanroom-home:/home/node \
  fabrica-cleanroom
