FROM node:24.14.1-slim

WORKDIR /frontend

RUN corepack enable

COPY package.json pnpm-lock.yaml pnpm-workspace.yaml ./
RUN pnpm install --frozen-lockfile

COPY . .

CMD ["sh", "-c", "exec ./node_modules/.bin/vite --host --port ${DOCKER_PORT}"]
