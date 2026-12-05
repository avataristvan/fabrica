# Clean-room environment for trying Fabrica the way a stranger would:
# public GitHub clone, no host ~/.claude, no local checkout mounted.
FROM node:22-bookworm-slim

RUN apt-get update \
 && apt-get install -y --no-install-recommends git ca-certificates python3 less \
 && rm -rf /var/lib/apt/lists/*

RUN npm install -g @anthropic-ai/claude-code && npm cache clean --force

# Work as an ordinary user (the image's `node` user, uid 1000), not root.
USER node
WORKDIR /home/node
# A neutral commit identity, so no real name or email lands in a commit or a recording.
RUN git config --global user.name "Demo User" \
 && git config --global user.email "demo@example.com" \
 && git config --global init.defaultBranch main
ENV PATH=/home/node/.local/bin:$PATH
CMD ["bash"]
