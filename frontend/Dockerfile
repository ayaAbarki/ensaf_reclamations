# ---- Étape 1 : compilation de React ----
FROM node:22-alpine AS build
WORKDIR /app

# npm ci installe exactement les versions de package-lock.json
COPY package.json package-lock.json ./
RUN npm ci

COPY . .
RUN npm run build

# ---- Étape 2 : image finale, Nginx seul (ni Node ni code source) ----
# Variante "unprivileged" : Nginx tourne en non-root et écoute sur 8080
FROM nginxinc/nginx-unprivileged:1.27-alpine

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html

EXPOSE 8080
