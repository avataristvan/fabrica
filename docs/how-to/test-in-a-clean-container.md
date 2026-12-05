# How to try Fabrica in a clean container

A Docker container that stands in for a stranger's machine: Claude Code, Python 3 and git, and nothing from your host (no `~/.claude`, no local checkout). Use it to check that the README install works from the public repository, as a clean session for research, or as the set for a demo recording.

## Start it

```bash
scripts/cleanroom/run.sh
```

The first run builds the image `fabrica-cleanroom` (Debian, Node 22, Python 3.11, Claude Code from npm) and opens a shell as the ordinary user `node`. The container's home directory lives in the named volume `fabrica-cleanroom-home`, so the login, the plugin install, the clone and `demo/` survive between runs. To rebuild the image with a newer Claude Code: `docker rmi fabrica-cleanroom`, then start again.

## Log in

Run `claude` in the container and pick the subscription login. It prints a link: open it in a browser on the host, sign in, and paste the code it shows back into the container. Credentials stay in the volume; nothing is mounted from the host.

## Follow the README

Inside the container, run the [Install](../../README.md#install) and [Try it](../../README.md#try-it) steps exactly as written, from the home directory. Then start `claude` in `demo/`, run `/fabrica:setup`, and ask the librarian question from the README.

## Start over

```bash
docker volume rm fabrica-cleanroom-home   # forget login, plugin, clone and demo/
```

The next start is a new stranger with an empty home directory, who has to log in again.
