ARG BASE_IMAGE=pytorch/pytorch:2.9.0-cuda13.0-cudnn9-runtime

FROM ${BASE_IMAGE}

ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=Etc/UTC

RUN apt-get update && apt-get install -y \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /module

COPY ./requirements.txt ./

RUN pip install -r requirements.txt

COPY ./app/main.py /module/main.py
COPY ./app/config /module/config
COPY ./app/schema /module/schema
COPY ./app/src /module/src
COPY ./data /module/data
