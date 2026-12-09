#!/bin/bash
set -e

docker compose up -d --build --wait
curl -f http://localhost/health
avant=$(curl -fs http://localhost/visits)
echo "$avant"

docker compose down
docker compose up -d --wait
apres=$(curl -fs http://localhost/visits)
echo "$apres"

docker compose down
echo "Tests terminés"