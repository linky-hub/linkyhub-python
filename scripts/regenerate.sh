#!/usr/bin/env bash
# Regenerates the low-level client from openapi.json. Hand-written code is never touched.
# Usage: scripts/regenerate.sh [--offline]   (--offline reuses the committed openapi.json)
set -euo pipefail
cd "$(dirname "$0")/.."
GEN_VERSION=v7.17.0
if [ "${1:-}" != "--offline" ]; then
  curl -fsSL https://raw.githubusercontent.com/linky-hub/linkyhub-openapi/main/openapi.json -o openapi.json.new \
    || curl -fsSL https://linkyhub.net/api/v3/openapi.json -o openapi.json.new
  mv openapi.json.new openapi.json
fi
# Empty `{}` maps crash the Python generator (NPE on nullable free-form objects); without the key it is the same free-form dict.
node -e 'const fs=require("fs");const s=JSON.parse(fs.readFileSync("openapi.json","utf8"));(function w(n){if(!n||typeof n!=="object")return;if(n.additionalProperties&&typeof n.additionalProperties==="object"&&!Object.keys(n.additionalProperties).length)delete n.additionalProperties;Object.values(n).forEach(w)})(s);fs.writeFileSync("openapi.json",JSON.stringify(s,null,2)+"\n")'
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT; mkdir "$tmp/out"
# Spec in and code out over stdin/stdout, so no volume mount is needed (works with colima/remote docker).
tar c openapi.json | docker run --rm -i --entrypoint sh openapitools/openapi-generator-cli:$GEN_VERSION -c \
  'mkdir /w && tar x -C /w && java -jar /opt/openapi-generator/modules/openapi-generator-cli/target/openapi-generator-cli.jar generate -i /w/openapi.json -g python -o /w/out --skip-validate-spec --additional-properties=packageName=linkyhub_api,projectName=linkyhub,library=urllib3 >&2 && tar c -C /w/out .' | tar x -C "$tmp/out"
rm -rf linkyhub_api && mkdir -p docs
cp -R "$tmp/out/linkyhub_api" linkyhub_api && rm -rf docs/api && cp -R "$tmp/out/docs" docs/api
