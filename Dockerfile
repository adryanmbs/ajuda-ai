# Imagem da API para o Cloud Run. O front vai separado para o Firebase Hosting.
FROM node:22-slim
ENV NODE_ENV=production
WORKDIR /app
COPY package.json package-lock.json ./
COPY server/package.json server/
COPY web/package.json web/
RUN npm ci --workspace server --omit=dev
COPY server/src server/src
WORKDIR /app/server
CMD ["node", "src/index.js"]
