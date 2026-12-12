#!/bin/sh
# Download candidate clips one at a time (TikTok blocks bursts).
# usage: sh tools/download.sh OUT_DIR URL [URL ...]
# Prints uploader|views|seconds|size per clip. A failed URL is retried once after 15 s.
# Never use --impersonate or any other bot-detection bypass: plain retries only.
OUT="$1"; shift; mkdir -p "$OUT"
for u in "$@"; do
  for try in 1 2; do
    r=$(yt-dlp -P "$OUT" -o "%(uploader)s_%(id)s.%(ext)s" --print after_move:"%(uploader)s|%(view_count)s|%(duration)s|%(width)sx%(height)s" \
        --no-simulate -q "$u" 2>&1 | grep -v WARNING)
    case "$r" in ERROR*) [ $try = 1 ] && { sleep 15; continue; }; echo "FAILED $u: ${r%%;*}";; *) echo "$r";; esac
    break
  done
  sleep 4
done
