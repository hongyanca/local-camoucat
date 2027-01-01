#!/usr/bin/env bash

docker builder prune --all --force
docker build -t local-camoucat:latest -t local-camoucat:latest -t local-camoucat:$(date "+%Y%m%d").1 .
