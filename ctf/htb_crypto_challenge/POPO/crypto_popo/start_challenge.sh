#!/bin/bash

PORT=4242
if [ $# -gt 0 ]; then
	PORT=${1}
fi

SHOWCASE="[+] STARTING CHALLENGE ON 0.0.0.0 $PORT"

while :; do
	echo $SHOWCASE
	nc -lnvp $PORT -e "/usr/bin/python server.py"
	clear
done

