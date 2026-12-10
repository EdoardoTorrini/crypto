#!/bin/bash

PORT=4242
if [ $# -gt 0 ]; then
	PORT=${1}
fi

SHOWCASE="[+] STARTING CHALLENGE ON 0.0.0.0 $PORT"
export FLAG="CCIT{1_4m_pr0ud_0f_y0u}"
echo "$SHOWCASE"
socat TCP-LISTEN:"$PORT",fork EXEC:./challenge.py
